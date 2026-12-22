"""Hybrid search: order comes from RRF, the displayed score is cosine similarity."""

from types import SimpleNamespace

from app.services import search


def _row(fid, cosine=None):
    return SimpleNamespace(
        id=fid,
        name=f"F{fid}",
        affiliation="Stanford CS",
        h_index=20,
        paper_count=10,
        semantic_scholar_id=str(fid),
        research_tags=[],
        similarity=cosine,
    )


class _Result:
    def __init__(self, rows):
        self._rows = rows

    def fetchall(self):
        return self._rows


class _PaperQuery:
    def filter(self, *a):
        return self

    def order_by(self, *a):
        return self

    def all(self):
        return []


class FakeDB:
    """Answers the two raw SQL queries search_faculty_hybrid makes."""

    def __init__(self, vector_rows, cosines):
        self.vector_rows = vector_rows
        self.cosines = cosines
        self.detail_params = None

    def execute(self, stmt, params):
        sql = str(stmt)
        if "ORDER BY embedding" in sql:
            return _Result(self.vector_rows)
        if "ANY(:faculty_ids)" in sql:
            self.detail_params = params
            return _Result(
                [_row(fid, self.cosines[fid]) for fid in params["faculty_ids"]]
            )
        raise AssertionError(f"unexpected SQL: {sql}")

    def query(self, *a):
        return _PaperQuery()


VECTOR_ROWS = [_row(1, 0.62), _row(2, 0.58), _row(3, 0.55)]
COSINES = {1: 0.62, 2: 0.58, 3: 0.55, 4: 0.41}


def _hybrid(monkeypatch, limit):
    # vector ranks: 1, 2, 3 ; full-text ranks: 3, 4 (4 is full-text only)
    monkeypatch.setattr(
        search, "search_faculty_fulltext", lambda **kw: [(3, 0.9), (4, 0.5)]
    )
    db = FakeDB(VECTOR_ROWS, COSINES)
    results = search.search_faculty_hybrid(
        db=db, query="q", embedding=[0.1] * 3, limit=limit
    )
    return db, results


def test_similarity_is_cosine_and_list_reads_high_to_low(monkeypatch):
    db, results = _hybrid(monkeypatch, limit=4)
    assert [r.faculty.id for r in results] == [1, 2, 3, 4]
    assert [r.similarity for r in results] == [0.62, 0.58, 0.55, 0.41]
    # the details query must receive the query embedding to compute cosine
    assert "embedding" in db.detail_params


def test_rrf_still_decides_who_makes_the_list(monkeypatch):
    # RRF top 2 is [3 (in both lists), 1]; id 2 has a higher cosine than 3 but is cut
    _, results = _hybrid(monkeypatch, limit=2)
    assert [r.faculty.id for r in results] == [1, 3]


def test_fulltext_leg_skips_rows_without_embedding():
    captured = {}

    class _DB:
        def execute(self, stmt, params):
            captured["sql"] = str(stmt)
            return _Result([])

    search.search_faculty_fulltext(db=_DB(), query="q")
    assert "embedding IS NOT NULL" in captured["sql"]


def test_similarity_in_unit_range_not_rrf_scale(monkeypatch):
    monkeypatch.setattr(search, "search_faculty_fulltext", lambda **kw: [])
    db = FakeDB([_row(7, 0.47)], {7: 0.47})
    [result] = search.search_faculty_hybrid(
        db=db, query="q", embedding=[0.1] * 3, limit=5
    )
    assert result.similarity > 1 / 30  # RRF tops out at 2/61, about 0.033
