from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models import Paper
from app.schemas import SearchResult
from app.services.institutions import prefixes_for

RRF_K_CONSTANT = 60
FULLTEXT_SEARCH_LIMIT = 50
VECTOR_SEARCH_LIMIT = 50
MAX_PAPERS_PER_FACULTY = 5

# Columns every result card needs. The status ones come from the OpenAlex/ORCID
# check (scripts/refresh_faculty.py); rows it hasn't reached yet have them empty.
FACULTY_COLUMNS = """id, name, affiliation, h_index, paper_count, semantic_scholar_id,
                research_tags, homepage, openalex_id, orcid, status, status_source,
                status_note, checked_at"""

# Professors who moved to another school are hidden unless the user asks to see
# everyone. Not-found ('unresolved') rows stay visible with a label: a spot check of
# 20 found over half were real faculty whose stored names were garbled.
HIDDEN_STATUSES_SQL = "(status IS NULL OR status <> 'moved')"


def faculty_fields(row) -> dict:
    """One faculty row from a raw SQL query, shaped for FacultyResponse."""
    return {
        "id": row.id,
        "name": row.name,
        "affiliation": row.affiliation,
        "h_index": row.h_index,
        "paper_count": row.paper_count,
        "semantic_scholar_id": row.semantic_scholar_id,
        "research_tags": row.research_tags or [],
        "homepage": row.homepage,
        "openalex_id": row.openalex_id,
        "orcid": row.orcid,
        "status": row.status,
        "status_source": row.status_source,
        "status_note": row.status_note,
        "checked_at": row.checked_at,
    }


def _base_filters(min_h_index: int, show_all: bool) -> list[str]:
    where = ["embedding IS NOT NULL", "h_index >= :min_h"]
    if not show_all:
        where.append(HIDDEN_STATUSES_SQL)
    return where


def _build_university_filter(universities: list[str], params: dict) -> str:
    """
    Build a SQL filter clause for university chips.
    Each chip expands to its affiliation prefixes (institutions.prefixes_for); a label
    matches a prefix it starts with, or the prefix itself with spaces trimmed.
    Values go in as bind parameters (added to params), never pasted into the SQL text.
    """

    def _escape(s: str) -> str:
        # escape LIKE wildcards so a name matches literally
        return s.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")

    conditions = []
    for i, uni in enumerate(universities):
        for j, prefix in enumerate(prefixes_for(uni)):
            key = f"uni_{i}_{j}"
            params[key] = _escape(prefix) + "%"
            params[key + "_exact"] = _escape(prefix.strip())
            conditions.append(
                f"affiliation ILIKE :{key} OR affiliation ILIKE :{key}_exact"
            )
    return "(" + " OR ".join(conditions) + ")"


def search_faculty_fulltext(
    db: Session,
    query: str,
    limit: int = 50,
    min_h_index: int = 0,
    universities: list[str] | None = None,
    show_all: bool = False,
) -> list[tuple[int, float]]:
    """
    Search faculty using PostgreSQL full-text search.
    Returns list of (faculty_id, ts_rank_score) tuples.
    """
    # rows without an embedding have no similarity to show, so skip them here too
    where_clauses = _base_filters(min_h_index, show_all)
    params = {"query": query, "min_h": min_h_index, "limit": limit}

    if universities:
        where_clauses.append(_build_university_filter(universities, params))

    where_sql = " AND ".join(where_clauses)

    results = db.execute(
        text(f"""
            SELECT id, ts_rank(search_vector, plainto_tsquery('english', :query)) as rank
            FROM faculty
            WHERE search_vector @@ plainto_tsquery('english', :query)
              AND {where_sql}
            ORDER BY rank DESC
            LIMIT :limit
        """),
        params,
    ).fetchall()

    return [(row.id, float(row.rank)) for row in results]


def search_faculty_by_embedding(
    db: Session,
    embedding: list[float],
    limit: int = 10,
    min_h_index: int = 0,
    universities: list[str] | None = None,
    show_all: bool = False,
) -> list[SearchResult]:
    """
    Search faculty by embedding vector similarity and return results with top papers.
    Optimized to avoid N+1 queries by batch-fetching papers.
    """
    where_clauses = _base_filters(min_h_index, show_all)
    params = {"embedding": str(embedding), "min_h": min_h_index, "limit": limit}

    if universities:
        where_clauses.append(_build_university_filter(universities, params))

    where_sql = " AND ".join(where_clauses)

    results = db.execute(
        text(f"""
            SELECT
                {FACULTY_COLUMNS},
                1 - (embedding <=> :embedding) as similarity
            FROM faculty
            WHERE {where_sql}
            ORDER BY embedding <=> :embedding
            LIMIT :limit
        """),
        params,
    ).fetchall()

    if not results:
        return []

    faculty_ids = [row.id for row in results]

    papers_query = (
        db.query(Paper)
        .filter(Paper.faculty_id.in_(faculty_ids))
        .order_by(Paper.citation_count.desc())
        .all()
    )

    papers_by_faculty = {}
    for paper in papers_query:
        if paper.faculty_id not in papers_by_faculty:
            papers_by_faculty[paper.faculty_id] = []
        if len(papers_by_faculty[paper.faculty_id]) < MAX_PAPERS_PER_FACULTY:
            papers_by_faculty[paper.faculty_id].append(paper)

    search_results = []
    for row in results:
        papers = papers_by_faculty.get(row.id, [])

        search_results.append(
            SearchResult(
                faculty=faculty_fields(row),
                similarity=float(row.similarity),
                papers=[
                    {
                        "id": p.id,
                        "title": p.title,
                        "year": p.year,
                        "venue": p.venue,
                        "citation_count": p.citation_count,
                    }
                    for p in papers
                ],
            )
        )

    return search_results


def search_faculty_hybrid(
    db: Session,
    query: str,
    embedding: list[float],
    limit: int = 10,
    min_h_index: int = 0,
    universities: list[str] | None = None,
    show_all: bool = False,
    k: int = RRF_K_CONSTANT,
) -> list[SearchResult]:
    """
    Hybrid search combining BM25 full-text search with vector semantic search using RRF.

    RRF (Reciprocal Rank Fusion) formula: score = sum(1 / (k + rank))
    where k=60 is the standard constant for search result fusion.
    """
    where_clauses = _base_filters(min_h_index, show_all)
    params = {
        "embedding": str(embedding),
        "min_h": min_h_index,
        "vector_limit": VECTOR_SEARCH_LIMIT,
    }

    if universities:
        where_clauses.append(_build_university_filter(universities, params))

    where_sql = " AND ".join(where_clauses)

    vector_results = db.execute(
        text(f"""
            SELECT
                {FACULTY_COLUMNS},
                1 - (embedding <=> :embedding) as similarity
            FROM faculty
            WHERE {where_sql}
            ORDER BY embedding <=> :embedding
            LIMIT :vector_limit
        """),
        params,
    ).fetchall()

    fulltext_results = search_faculty_fulltext(
        db=db,
        query=query,
        limit=FULLTEXT_SEARCH_LIMIT,
        min_h_index=min_h_index,
        universities=universities,
        show_all=show_all,
    )

    vector_ranks = {row.id: rank + 1 for rank, row in enumerate(vector_results)}
    fulltext_ranks = {
        faculty_id: rank + 1 for rank, (faculty_id, _) in enumerate(fulltext_results)
    }

    all_faculty_ids = set(vector_ranks.keys()) | set(fulltext_ranks.keys())

    rrf_scores = {}
    for faculty_id in all_faculty_ids:
        score = 0.0
        if faculty_id in vector_ranks:
            score += 1.0 / (k + vector_ranks[faculty_id])
        if faculty_id in fulltext_ranks:
            score += 1.0 / (k + fulltext_ranks[faculty_id])
        rrf_scores[faculty_id] = score

    top_faculty_ids = sorted(
        rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True
    )[:limit]

    if not top_faculty_ids:
        return []

    # RRF decides the order; the score shown to users is cosine similarity (0-1),
    # the same scale CV upload and Explore return. RRF values top out near 0.033.
    faculty_details = db.execute(
        text(f"""
            SELECT
                {FACULTY_COLUMNS},
                1 - (embedding <=> :embedding) as similarity
            FROM faculty
            WHERE id = ANY(:faculty_ids)
        """),
        {"faculty_ids": top_faculty_ids, "embedding": str(embedding)},
    ).fetchall()

    faculty_map = {row.id: row for row in faculty_details}

    papers_query = (
        db.query(Paper)
        .filter(Paper.faculty_id.in_(top_faculty_ids))
        .order_by(Paper.citation_count.desc())
        .all()
    )

    papers_by_faculty = {}
    for paper in papers_query:
        if paper.faculty_id not in papers_by_faculty:
            papers_by_faculty[paper.faculty_id] = []
        if len(papers_by_faculty[paper.faculty_id]) < MAX_PAPERS_PER_FACULTY:
            papers_by_faculty[paper.faculty_id].append(paper)

    search_results = []
    for faculty_id in top_faculty_ids:
        if faculty_id not in faculty_map:
            continue

        row = faculty_map[faculty_id]
        papers = papers_by_faculty.get(faculty_id, [])

        search_results.append(
            SearchResult(
                faculty=faculty_fields(row),
                similarity=float(row.similarity or 0.0),
                papers=[
                    {
                        "id": p.id,
                        "title": p.title,
                        "year": p.year,
                        "venue": p.venue,
                        "citation_count": p.citation_count,
                    }
                    for p in papers
                ],
            )
        )

    # RRF picked who is in the list; show them by the score the user sees,
    # so the % match reads high to low down the page.
    search_results.sort(key=lambda r: r.similarity, reverse=True)
    return search_results
