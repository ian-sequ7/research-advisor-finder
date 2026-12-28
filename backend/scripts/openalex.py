"""Find a professor in OpenAlex and get their papers.

OpenAlex links authors to institutions, so we search for a name *at a school*
instead of guessing from profile size. Docs: https://help.openalex.org/api

Costs (Dec 2026): a search is $0.001, a list/filter call $0.0001, one record by ID is
free. A free key gets $1/day. Every response says what it cost; we add it up in
`spent_usd` so the refresh job can stop at a budget.
"""

import os
import re
import time

import requests

from names import clean_name, names_loosely_match, names_match

API = "https://api.openalex.org"
RETRIES = 3  # for network errors and 5xx: waits 2s, 4s, 8s
MAX_WAIT = 600  # longest Retry-After we will sleep through (new keys are paced)
AUTHOR_FIELDS = (
    "id,display_name,display_name_alternatives,orcid,works_count,cited_by_count,"
    "summary_stats"
)
WORK_FIELDS = (
    "id,title,publication_year,cited_by_count,abstract_inverted_index,primary_location"
)
DOMINANCE = (
    2  # with several same-name authors at a school, the biggest must be 2x the next
)

spent_usd = 0.0


class OutOfBudget(Exception):
    """Today's OpenAlex budget is used up. Run the job again after it resets."""


def _headers() -> dict:
    # read at call time; the key stays out of URLs and logs
    key = os.environ.get("OPENALEX_API_KEY")
    return {"Authorization": f"Bearer {key}"} if key else {}


def oa_get(path: str, params: dict) -> dict | None:
    """GET an OpenAlex endpoint. Waits when asked to (429), retries 5xx and network
    errors, raises OutOfBudget when the daily budget is spent, None on other errors."""
    global spent_usd
    failures = 0
    while True:
        try:
            resp = requests.get(
                f"{API}/{path}", params=params, headers=_headers(), timeout=30
            )
        except requests.RequestException as e:
            print(f"  Network error: {type(e).__name__}")
            resp = None

        if resp is not None:
            spent_usd += float(resp.headers.get("x-ratelimit-cost-usd") or 0)
            if resp.status_code < 400:
                return resp.json()
            if resp.status_code == 429:
                body = _json(resp)
                if body.get("reason") == "daily_budget":
                    raise OutOfBudget(body.get("message", "daily budget used up"))
                wait = min(int(resp.headers.get("Retry-After") or 1), MAX_WAIT)
                if wait > 5:
                    print(f"  OpenAlex asked us to wait {wait}s...")
                time.sleep(wait)
                continue
            if resp.status_code < 500:
                print(f"  HTTP {resp.status_code} from OpenAlex /{path}")
                return None

        failures += 1
        if failures > RETRIES:
            return None
        time.sleep(2**failures)


def _json(resp) -> dict:
    try:
        body = resp.json()
        return body if isinstance(body, dict) else {}
    except ValueError:
        return {}


def short_id(url_or_id: str) -> str:
    """ "https://openalex.org/A123" -> "A123"."""
    return url_or_id.rsplit("/", 1)[-1]


def find_author(name: str, institution_ids: list[str]) -> dict | None:
    """The author with this name who has worked at one of these institutions.

    None when nobody matches, or when two same-name people are too close to tell apart.
    """
    if not institution_ids:
        return None
    listed = clean_name(name)
    data = oa_get(
        "authors",
        {
            "search": listed,
            # "|" means OR. Never "+": requests sends it as %2B and the filter breaks.
            "filter": "affiliations.institution.lineage:" + "|".join(institution_ids),
            "per-page": 25,
            "select": AUTHOR_FIELDS,
        },
    )
    matches = [
        a
        for a in (data or {}).get("results") or []
        if any(
            names_match(n, listed)
            for n in [a["display_name"], *(a.get("display_name_alternatives") or [])]
        )
    ]
    return _pick(matches)


def _pick(matches: list[dict]) -> dict | None:
    """One clear person, or None when two same-name profiles are too close to tell apart."""
    if not matches:
        return None
    matches.sort(key=lambda a: a.get("works_count") or 0, reverse=True)
    if len(matches) == 1:
        return matches[0]
    best, second = (m.get("works_count") or 0 for m in matches[:2])
    return matches[0] if best >= DOMINANCE * max(second, 1) else None


def find_author_loosely(name: str, institution_ids: list[str]) -> dict | None:
    """Second try when find_author finds nobody: search the school for each longer
    word of the name (surname first) and accept looser fits, like "Dan Zhuo" for
    Danyang Zhuo or "S. Nader" for Nader Sehatbakhsh. Costs one or two searches."""
    if not institution_ids:
        return None
    listed = clean_name(name)
    words = [w for w in re.split(r"[\s.]+", listed) if len(w) > 1]
    for word in reversed(words):
        data = oa_get(
            "authors",
            {
                "search": word,
                "filter": "affiliations.institution.lineage:"
                + "|".join(institution_ids),
                "per-page": 100,
                "select": AUTHOR_FIELDS,
            },
        )
        matches = [
            a
            for a in (data or {}).get("results") or []
            if any(
                names_loosely_match(n, listed)
                for n in [
                    a["display_name"],
                    *(a.get("display_name_alternatives") or []),
                ]
            )
        ]
        if matches:
            return _pick(matches)
    return None


def abstract_text(inverted_index: dict | None) -> str | None:
    """OpenAlex stores abstracts as {word: [positions]}; put the words back in order."""
    if not inverted_index:
        return None
    words = sorted(
        (pos, word) for word, positions in inverted_index.items() for pos in positions
    )
    return " ".join(word for _, word in words)


def top_works(author_id: str, n: int = 20) -> list[dict]:
    """The author's n most-cited works, as plain dicts ready for the papers table."""
    data = oa_get(
        "works",
        {
            "filter": f"author.id:{short_id(author_id)}",
            "sort": "cited_by_count:desc",
            "per-page": n,
            "select": WORK_FIELDS,
        },
    )
    papers = []
    for w in (data or {}).get("results") or []:
        if not w.get("title"):
            continue
        source = (w.get("primary_location") or {}).get("source") or {}
        papers.append(
            {
                "title": w["title"],
                "abstract": abstract_text(w.get("abstract_inverted_index")),
                "year": w.get("publication_year"),
                "venue": (source.get("display_name") or "")[:500] or None,
                "citation_count": w.get("cited_by_count"),
            }
        )
    return papers


# What counts as a paper. OpenAlex's own works_count also counts datasets, data
# components and the like, which pushed some profiles to thousands of "papers".
PAPER_TYPES = "article|review|conference-paper|book|book-chapter"


def paper_count(author_id: str) -> int | None:
    """How many real publications the author has (one cheap list call)."""
    data = oa_get(
        "works",
        {
            "filter": f"author.id:{short_id(author_id)},type:{PAPER_TYPES}",
            "per-page": 1,
            "select": "id",
        },
    )
    return ((data or {}).get("meta") or {}).get("count")


def work_titles(author_id: str, n: int = 100) -> list[str]:
    """Titles of the author's n most-cited works (one cheap list call, no abstracts)."""
    data = oa_get(
        "works",
        {
            "filter": f"author.id:{short_id(author_id)}",
            "sort": "cited_by_count:desc",
            "per-page": n,
            "select": "title",
        },
    )
    return [w["title"] for w in (data or {}).get("results") or [] if w.get("title")]


def recent_papers_at(
    author_id: str, institution_ids: list[str], since_year: int
) -> tuple[int, int]:
    """(papers at the school, all papers) since since_year, counting only the author's
    *own* affiliation on each paper, not their co-authors'. A co-author's school
    is how OpenAlex's "last known institution" gets things wrong."""
    aid = short_id(author_id)
    data = oa_get(
        "works",
        {
            "filter": f"author.id:{aid},publication_year:>{since_year - 1}",
            "per-page": 100,
            "select": "id,authorships",
        },
    )
    at_school = total = 0
    for w in (data or {}).get("results") or []:
        mine = [
            a
            for a in w.get("authorships") or []
            if short_id((a.get("author") or {}).get("id") or "") == aid
        ]
        if not mine:
            continue
        total += 1
        lineage = {
            short_id(x)
            for a in mine
            for inst in a.get("institutions") or []
            for x in inst.get("lineage") or [inst.get("id") or ""]
        }
        if lineage & set(institution_ids):
            at_school += 1
    return at_school, total
