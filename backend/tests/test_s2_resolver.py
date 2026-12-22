"""Picking the right Semantic Scholar profile for a listed faculty name."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))

import s2_resolver as r  # noqa: E402


def _c(aid, name, papers, h=0, affs=()):
    return {
        "authorId": aid,
        "name": name,
        "paperCount": papers,
        "hIndex": h,
        "affiliations": list(affs),
    }


def test_clean_name_drops_notes():
    assert r.clean_name("Petra Todd (UPenn)") == "Petra Todd"
    assert r.clean_name("  J.  Zico   Kolter ") == "J. Zico Kolter"


def test_full_profile_beats_fragment_of_same_person():
    # the real failure: limit=1 returned a 5-paper fragment (h=2) for a senior professor
    cands = [_c("frag", "J. Zico Kolter", 5, 2), _c("main", "J. Z. Kolter", 210, 58)]
    assert r.pick_candidate(cands, "J. Zico Kolter", "CMU ML")["authorId"] == "main"


def test_affiliation_match_beats_bigger_namesake():
    cands = [
        _c("other", "Wei Wang", 900, 70, ["Tsinghua University"]),
        _c("ours", "Wei Wang", 150, 40, ["University of California, Los Angeles"]),
    ]
    assert r.pick_candidate(cands, "Wei Wang", "UCLA CS")["authorId"] == "ours"


def test_different_person_rejected():
    cands = [_c("x", "Michael Jordan-Smith", 300, 30), _c("y", "Jordan Michael", 50)]
    assert r.pick_candidate(cands, "Michael Jordan", "UC Berkeley CS") is None


def test_name_variants_accepted():
    assert r.names_match("Michael I. Jordan", "Michael Jordan")
    assert r.names_match("M. Jordan", "Michael Jordan")
    assert r.names_match("José Moura", "Jose Moura")
    assert not r.names_match("Mark Jordan", "Michael Jordan")
    assert not r.names_match("Michael Jordan", "Michael Jordanov")


def test_no_candidates():
    assert r.pick_candidate([], "Anyone", "MIT") is None


def test_school_terms():
    assert "massachusetts institute of technology" in r.school_terms("MIT Economics")
    assert "carnegie mellon" in r.school_terms("CMU ML")
    assert "texas at austin" in r.school_terms("UT_Austin_ECE")
    assert "pennsylvania" in r.school_terms("Penn_Biostatistics")


class _Resp:
    def __init__(self, status, payload=None):
        self.status_code, self._p = status, payload or {}

    def json(self):
        return self._p

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(self.status_code)


def test_get_retries_429_then_succeeds(monkeypatch):
    calls, sleeps = [], []
    seq = [_Resp(429), _Resp(503), _Resp(200, {"ok": 1})]
    monkeypatch.setattr(
        r.requests, "get", lambda *a, **k: calls.append(1) or seq.pop(0)
    )
    monkeypatch.setattr(r.time, "sleep", sleeps.append)
    assert r.s2_get("u", {}) == {"ok": 1}
    assert len(calls) == 3 and sleeps == [2, 4]


def test_get_gives_up_and_returns_none(monkeypatch):
    monkeypatch.setattr(r.requests, "get", lambda *a, **k: _Resp(429))
    monkeypatch.setattr(r.time, "sleep", lambda s: None)
    assert r.s2_get("u", {}) is None


def test_get_does_not_retry_404(monkeypatch):
    calls = []
    monkeypatch.setattr(
        r.requests, "get", lambda *a, **k: calls.append(1) or _Resp(404)
    )
    monkeypatch.setattr(r.time, "sleep", lambda s: None)
    assert r.s2_get("u", {}) is None and len(calls) == 1


def test_name_suffixes_ignored():
    assert r.names_match("William H. Green", "William H. Green Jr.")
    assert r.names_match("John J. Donohue", "John J. Donohue III")
    assert r.names_match("Jairo Velasco Jr", "Jairo Velasco")


def test_hyphenated_surname_must_match_whole():
    assert not r.names_match("Ana G. Hernández-Reynoso", "Ana Reynoso")
    assert r.names_match("A. Safavi-Naeini", "Amir Safavi-Naeini")
    assert r.names_match("E. Taciroǧlu", "Ertugrul Taciroglu")


def test_close_namesakes_are_ambiguous():
    # two sizeable "J. Hogan" profiles: can't tell which one is the MIT one
    cands = [_c("a", "J. Hogan", 77, 17), _c("b", "J. Hogan", 47, 12)]
    assert r.pick_candidate(cands, "James Hogan", "MIT Media Lab") is None


def test_small_best_profile_not_worth_switching():
    cands = [_c("a", "Jim Carlson", 13, 6), _c("b", "J. Carlson", 8, 3)]
    assert r.pick_candidate(cands, "Jim Carlson", "Utah Mathematics") is None


def test_dominant_profile_wins_even_with_split_profiles():
    cands = [_c("a", "Lerrel Pinto", 70, 42), _c("b", "Lerrel Pinto", 28, 20)]
    assert r.pick_candidate(cands, "Lerrel Pinto", "NYU CS")["authorId"] == "a"


def test_affiliation_fit_settles_close_namesakes():
    cands = [
        _c("a", "J. Hogan", 77, 17, ["Boston University"]),
        _c("b", "J. Hogan", 47, 12, ["MIT Media Lab"]),
    ]
    assert r.pick_candidate(cands, "James Hogan", "MIT Media Lab")["authorId"] == "b"
