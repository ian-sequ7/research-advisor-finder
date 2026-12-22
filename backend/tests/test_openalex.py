"""OpenAlex and ORCID lookups, with every HTTP response faked (no network, no key)."""

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))

import openalex as oa  # noqa: E402
import orcid  # noqa: E402

HARVARD, MIT = "I136199984", "I63966007"


class FakeResp:
    def __init__(self, status=200, body=None, headers=None):
        self.status_code = status
        self._body = body if body is not None else {}
        self.headers = headers or {}

    def json(self):
        return self._body


@pytest.fixture
def calls(monkeypatch):
    """Queue fake responses; records each request's params and headers."""
    queue, seen = [], []

    def fake_get(url, params=None, headers=None, timeout=None):
        seen.append({"url": url, "params": params, "headers": headers})
        return queue.pop(0)

    monkeypatch.setattr(oa.requests, "get", fake_get)
    monkeypatch.setattr(oa.time, "sleep", lambda s: None)
    monkeypatch.setattr(oa, "spent_usd", 0.0)
    return queue, seen


def _author(aid, name, works, alts=(), orcid_url=None):
    return {
        "id": f"https://openalex.org/{aid}",
        "display_name": name,
        "display_name_alternatives": list(alts),
        "works_count": works,
        "orcid": orcid_url,
    }


def test_key_goes_in_header_not_url(calls, monkeypatch):
    queue, seen = calls
    monkeypatch.setenv("OPENALEX_API_KEY", "test-key")
    queue.append(FakeResp(body={"results": []}))
    oa.oa_get("authors", {"search": "x"})
    assert seen[0]["headers"] == {"Authorization": "Bearer test-key"}
    assert "test-key" not in str(seen[0]["params"])


def test_waits_when_asked_then_succeeds_and_adds_up_cost(calls):
    queue, _ = calls
    queue += [
        FakeResp(429, {"reason": "requests_per_second"}, {"Retry-After": "1"}),
        FakeResp(200, {"ok": True}, {"x-ratelimit-cost-usd": "0.001"}),
    ]
    assert oa.oa_get("authors", {}) == {"ok": True}
    assert oa.spent_usd == pytest.approx(0.001)


def test_daily_budget_stops_the_job(calls):
    queue, _ = calls
    queue.append(FakeResp(429, {"reason": "daily_budget", "message": "spent"}))
    with pytest.raises(oa.OutOfBudget):
        oa.oa_get("authors", {})


def test_404_is_not_retried(calls):
    queue, seen = calls
    queue.append(FakeResp(404))
    assert oa.oa_get("authors/A1", {}) is None
    assert len(seen) == 1


def test_find_author_filters_by_school_with_or_never_plus(calls):
    queue, seen = calls
    queue.append(FakeResp(body={"results": [_author("A1", "John F Quackenbush", 670)]}))
    got = oa.find_author("John Quackenbush", [HARVARD, MIT])
    assert got["id"].endswith("A1")
    flt = seen[0]["params"]["filter"]
    assert flt == f"affiliations.institution.lineage:{HARVARD}|{MIT}"
    assert "+" not in flt


def test_find_author_uses_alternative_names_and_nicknames(calls):
    queue, _ = calls
    queue.append(
        FakeResp(
            body={"results": [_author("A2", "W. H. Dow", 235, ["William H. Dow"])]}
        )
    )
    assert oa.find_author("Will Dow", [HARVARD])["id"].endswith("A2")


def test_find_author_rejects_other_names(calls):
    queue, _ = calls
    queue.append(
        FakeResp(body={"results": [_author("A3", "Ana G. Hernandez-Reynoso", 48)]})
    )
    assert oa.find_author("Ana Reynoso", [HARVARD]) is None


def test_two_close_namesakes_at_one_school_are_ambiguous(calls):
    queue, _ = calls
    queue.append(
        FakeResp(
            body={
                "results": [
                    _author("A4", "J. Hogan", 77),
                    _author("A5", "James Hogan", 47),
                ]
            }
        )
    )
    assert oa.find_author("James Hogan", [MIT]) is None


def test_dominant_profile_wins_over_a_fragment(calls):
    queue, _ = calls
    queue.append(
        FakeResp(
            body={
                "results": [
                    _author("A6", "S. Bhatia", 3),
                    _author("A7", "Sangeeta N. Bhatia", 433),
                ]
            }
        )
    )
    assert oa.find_author("Sangeeta Bhatia", [MIT])["id"].endswith("A7")


def test_no_school_means_no_lookup(calls):
    _, seen = calls
    assert oa.find_author("Anyone", []) is None
    assert seen == []


def test_abstract_rebuilt_in_order():
    assert (
        oa.abstract_text({"world": [1], "hello": [0], "again": [3], "hello,": [2]})
        == "hello world hello, again"
    )
    assert oa.abstract_text(None) is None


def test_top_works_maps_fields_and_skips_untitled(calls):
    queue, _ = calls
    queue.append(
        FakeResp(
            body={
                "results": [
                    {
                        "title": "Liver tissue engineering",
                        "publication_year": 2020,
                        "cited_by_count": 900,
                        "abstract_inverted_index": {"We": [0], "build": [1]},
                        "primary_location": {"source": {"display_name": "Nature"}},
                    },
                    {"title": None, "cited_by_count": 5},
                    {"title": "No venue", "primary_location": None},
                ]
            }
        )
    )
    papers = oa.top_works("https://openalex.org/A7")
    assert papers[0] == {
        "title": "Liver tissue engineering",
        "abstract": "We build",
        "year": 2020,
        "venue": "Nature",
        "citation_count": 900,
    }
    assert [p["title"] for p in papers] == ["Liver tissue engineering", "No venue"]


def _work(*authorships):
    return {"authorships": list(authorships)}


def _ship(aid, *inst_lineages):
    return {
        "author": {"id": f"https://openalex.org/{aid}"},
        "institutions": [
            {
                "id": f"https://openalex.org/{lin[0]}",
                "lineage": [f"https://openalex.org/{x}" for x in lin],
            }
            for lin in inst_lineages
        ],
    }


def test_recent_papers_count_only_the_authors_own_affiliation(calls):
    queue, _ = calls
    queue.append(
        FakeResp(
            body={
                "results": [
                    _work(
                        _ship("A1", ["I59270414"]), _ship("A9", [MIT])
                    ),  # co-author at MIT: not ours
                    _work(_ship("A1", ["I999", MIT])),  # sub-school of MIT: counts
                    _work(_ship("A1", ["I59270414"])),
                    _work(_ship("A9", [MIT])),  # A1 not on it at all
                ]
            }
        )
    )
    assert oa.recent_papers_at("A1", [MIT], 2024) == (1, 3)


def test_orcid_current_jobs_have_no_end_date():
    data = {
        "affiliation-group": [
            {
                "summaries": [
                    {
                        "employment-summary": {
                            "organization": {"name": "Rutgers"},
                            "end-date": {"year": {"value": "2017"}},
                        }
                    }
                ]
            },
            {
                "summaries": [
                    {
                        "employment-summary": {
                            "organization": {"name": "Indian Institute of Science"},
                            "end-date": None,
                        }
                    }
                ]
            },
        ]
    }
    assert orcid.parse_current(data) == ["Indian Institute of Science"]
    assert orcid.parse_current({}) == []
