"""Find the right Semantic Scholar author profile for a name from the faculty lists.

The old lookup took the first search hit (limit=1) with no checks. For many senior
faculty that hit was a small fragment profile (a handful of papers, h-index 0-2) or a
different person with the same name. Here we fetch several candidates, keep only the
ones whose name matches, and prefer an affiliation that fits the school, then the
fullest profile.
"""

import os
import re
import time
import unicodedata

import requests

S2_API = "https://api.semanticscholar.org/graph/v1"
SEARCH_FIELDS = "name,affiliations,paperCount,hIndex,citationCount"
CANDIDATES = 10
RETRIES = 3  # waits 2s, 4s, 8s on 429 / 5xx

# Words that, if found in a candidate's Semantic Scholar affiliations, mean the school
# in the list label. Keyed by the label's first word ("MIT Economics" -> "MIT").
_SCHOOL_NAMES = {
    "MIT": ["massachusetts institute of technology", "mit"],
    "Stanford": ["stanford"],
    "Berkeley": ["berkeley"],
    "CMU": ["carnegie mellon"],
    "Carnegie": ["carnegie mellon"],
    "Caltech": ["california institute of technology", "caltech"],
    "Harvard": ["harvard"],
    "Princeton": ["princeton"],
    "Yale": ["yale"],
    "Columbia": ["columbia"],
    "Cornell": ["cornell"],
    "UChicago": ["university of chicago"],
    "Northwestern": ["northwestern"],
    "Duke": ["duke"],
    "UPenn": ["pennsylvania", "upenn", "wharton"],
    "Penn": ["pennsylvania", "upenn", "wharton"],
    "Johns": ["johns hopkins"],
    "Brown": ["brown university"],
    "NYU": ["new york university", "nyu"],
    "UCLA": ["los angeles", "ucla"],
    "UCSD": ["san diego"],
    "UCSB": ["santa barbara"],
    "UCI": ["irvine"],
    "UCR": ["riverside"],
    "UCSC": ["santa cruz"],
    "SDSU": ["san diego state"],
    "UIUC": ["urbana", "illinois"],
    "UMich": ["michigan"],
    "Georgia": ["georgia institute of technology", "georgia tech"],
    "UT": ["texas at austin", "ut austin"],
    "Texas": ["texas"],
    "UW": ["university of washington"],
    "Wisconsin": ["wisconsin"],
    "UWisconsin": ["wisconsin"],
    "Minnesota": ["minnesota"],
    "Purdue": ["purdue"],
    "Maryland": ["maryland"],
    "UMaryland": ["maryland"],
    "UMD": ["maryland"],
    "USC": ["southern california"],
    "Rice": ["rice university"],
    "UNC": ["north carolina", "chapel hill"],
    "NC": ["north carolina state", "nc state"],
    "UMass": ["massachusetts amherst", "umass"],
    "Ohio": ["ohio state"],
    "Boston": ["boston university"],
    "Virginia": ["virginia tech", "virginia polytechnic"],
    "UVA": ["university of virginia"],
    "Rutgers": ["rutgers"],
    "Utah": ["utah"],
    "Delaware": ["delaware"],
    "Emory": ["emory"],
    "Pittsburgh": ["pittsburgh"],
    "Iowa": ["iowa state"],
    "Indiana": ["indiana"],
    "Syracuse": ["syracuse"],
    "Drexel": ["drexel"],
}
# Labels that start with "UC" name the campus next ("UC Berkeley CS", "UC Davis ...").
_UC_CAMPUS = {"Berkeley": "berkeley", "Davis": "davis", "Irvine": "irvine"}


def clean_name(name: str) -> str:
    """Drop notes like "(UPenn)" and collapse spaces."""
    return " ".join(re.sub(r"\([^)]*\)", " ", name).split())


_SUFFIXES = {"jr", "sr", "ii", "iii", "iv"}


def _norm(name: str) -> list[str]:
    """Lowercase ASCII name parts, without suffixes like "Jr." or "III"
    (Semantic Scholar profiles usually leave them out). A hyphenated part stays one
    part ("Safavi-Naeini" -> "safavinaeini"), so "Hernandez-Reynoso" != "Reynoso"."""
    text = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    parts = [re.sub(r"[^a-z]", "", w) for w in re.split(r"[\s.,]+", text.lower())]
    parts = [p for p in parts if p]
    while len(parts) > 1 and parts[-1] in _SUFFIXES:
        parts.pop()
    return parts


def names_match(candidate: str, listed: str) -> bool:
    """Same last name, and first names agree (a full first name or a matching initial).

    "Michael I. Jordan" and "M. Jordan" match "Michael Jordan"; "Mark Jordan" does not.
    """
    c, ls = _norm(candidate), _norm(listed)
    if not c or not ls or c[-1] != ls[-1]:
        return False
    cf, lf = c[0], ls[0]
    if len(cf) == 1 or len(lf) == 1:
        return cf[0] == lf[0]
    return cf == lf


def school_terms(label: str) -> list[str]:
    words = re.split(r"[ _]+", label.strip())
    if words[0] == "UC" and len(words) > 1:
        campus = _UC_CAMPUS.get(words[1])
        return [campus] if campus else []
    return _SCHOOL_NAMES.get(words[0], [])


def _affiliation_fits(candidate: dict, terms: list[str]) -> bool:
    affs = " | ".join(candidate.get("affiliations") or []).lower()
    return bool(terms) and any(re.search(rf"\b{re.escape(t)}\b", affs) for t in terms)


# Switch to a profile only when it clearly stands out: Semantic Scholar splits one
# person over several profiles and merges namesakes into others, so a slightly bigger
# "J. Hogan" is as likely to be someone else as the person we want.
MIN_PAPERS = 20
DOMINANCE = 2.0  # best must have at least 2x the papers of the next name match


def pick_candidate(candidates: list[dict], name: str, school: str) -> dict | None:
    """Best match among search hits, or None when nothing matches or it is ambiguous."""
    terms = school_terms(school)
    listed = clean_name(name)
    matches = [c for c in candidates if names_match(c.get("name") or "", listed)]
    if not matches:
        return None

    def papers(c: dict) -> int:
        return c.get("paperCount") or 0

    # an affiliation that names the school settles it
    fits = [c for c in matches if _affiliation_fits(c, terms)]
    if fits:
        return max(fits, key=papers)

    ranked = sorted(matches, key=papers, reverse=True)
    best = ranked[0]
    runner_up = papers(ranked[1]) if len(ranked) > 1 else 0
    if papers(best) >= MIN_PAPERS and papers(best) >= DOMINANCE * runner_up:
        return best
    return None


def _headers() -> dict:
    # read at call time: the fetch script loads backend/.env after importing this module
    key = os.environ.get("SEMANTIC_SCHOLAR_API_KEY")
    return {"x-api-key": key} if key else {}


def s2_get(url: str, params: dict) -> dict | None:
    """GET with retries on 429 and 5xx (exponential backoff). None on failure."""
    for attempt in range(RETRIES + 1):
        try:
            resp = requests.get(url, params=params, headers=_headers(), timeout=15)
        except requests.RequestException as e:
            print(f"  Network error: {e}")
            resp = None
        if resp is not None and resp.status_code < 400:
            return resp.json()
        retryable = resp is None or resp.status_code == 429 or resp.status_code >= 500
        if not retryable or attempt == RETRIES:
            if resp is not None:
                print(f"  HTTP {resp.status_code} for {url}")
            return None
        time.sleep(2 ** (attempt + 1))
    return None


def search_author(name: str, school: str) -> dict | None:
    """Best-matching author search hit for a listed name, or None."""
    data = s2_get(
        f"{S2_API}/author/search",
        {"query": clean_name(name), "limit": CANDIDATES, "fields": SEARCH_FIELDS},
    )
    return pick_candidate((data or {}).get("data") or [], name, school)
