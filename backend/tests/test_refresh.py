"""The refresh job's decisions: status, faculty-list name, duplicates. No DB, no network."""

import pathlib
import sys
from types import SimpleNamespace

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))

import refresh_faculty as rf  # noqa: E402


def test_orcid_naming_the_school_means_active():
    assert rf.decide_status(
        ["Harvard T.H. Chan School of Public Health"], (0, 0), "Harvard_Biostatistics"
    ) == ("active", "orcid", None)


def test_most_recent_papers_at_school_means_active():
    assert rf.decide_status(None, (53, 57), "Harvard CS") == ("active", "papers", None)


def test_orcid_elsewhere_but_papers_at_school_stays_active():
    # people often list only a hospital or institute in ORCID
    assert (
        rf.decide_status(["Broad Institute"], (20, 25), "MIT Biological Engineering")[0]
        == "active"
    )


def test_orcid_elsewhere_and_papers_elsewhere_means_moved():
    status, source, note = rf.decide_status(
        ["Indian Institute of Science Bangalore"], (0, 8), "Rutgers Computer Science"
    )
    assert (status, source) == ("moved", "orcid")
    assert "Indian Institute of Science" in note


def test_no_orcid_and_no_recent_papers_at_school_means_moved():
    assert rf.decide_status(None, (0, 6), "Princeton SPIA")[:2] == ("moved", "papers")


def test_one_odd_paper_does_not_move_anyone():
    # Vasconcelos: one 2026 paper listing Northwestern, rest UCSD
    assert rf.decide_status(None, (9, 10), "UCSD ECE")[0] == "active"


def test_too_few_recent_papers_is_unconfirmed_not_moved():
    assert rf.decide_status(None, (0, 2), "UCLA English")[0] == "unconfirmed"
    assert rf.decide_status([], (0, 0), "UCLA English")[0] == "unconfirmed"


def test_listed_name_prefers_the_faculty_list_spelling():
    assert rf.listed_name("J. Hoffmann", ["Jan Hoffmann", "Ana Lee"]) == "Jan Hoffmann"


def test_listed_name_keeps_a_full_stored_name_with_no_list_entry():
    assert rf.listed_name("Gall Kenneth", []) == "Gall Kenneth"
    assert rf.listed_name("T. K. Butrus", []) is None


def test_listed_name_ambiguous_list_gives_up():
    assert rf.listed_name("J. Wang", ["Jing Wang", "Jun Wang"]) is None


def _row(i, name, label):
    return SimpleNamespace(id=i, name=name, affiliation=label)


def test_same_person_at_same_school_is_a_duplicate():
    row = _row(1, "L. Kaelbling", "MIT")
    others = [_row(2, "Leslie Pack Kaelbling", "MIT CS")]
    assert rf.same_person_elsewhere("Leslie Kaelbling", row, others).id == 2


def test_same_name_at_another_school_is_not_a_duplicate():
    row = _row(1, "P. Diamond", "UCSD Physics")
    assert (
        rf.same_person_elsewhere(
            "Patrick Diamond", row, [_row(2, "Peter Diamond", "MIT Economics")]
        )
        is None
    )


def test_initials_never_count_as_a_duplicate():
    row = _row(1, "J. Wang", "UCLA CS")
    assert (
        rf.same_person_elsewhere("J. Wang", row, [_row(2, "Jing Wang", "UCLA CS")])
        is None
    )
    assert (
        rf.same_person_elsewhere("Jing Wang", row, [_row(2, "J. Wang", "UCLA Stats")])
        is None
    )


def test_lookup_retries_a_surname_first_name(monkeypatch):
    tried = []

    def fake_find(name, ids):
        tried.append(name)
        return {"id": "A1", "orcid": None} if name == "Haotian Jia" else None

    monkeypatch.setattr(rf.oa, "find_author", fake_find)
    monkeypatch.setattr(rf.oa, "recent_papers_at", lambda *a: (5, 6))
    info = rf.lookup("Jia Haotian", "UChicago Computer Science")
    assert tried == ["Jia Haotian", "Haotian Jia"]
    assert (
        info["found"] and info["name"] == "Haotian Jia" and info["status"] == "active"
    )


def test_lookup_does_not_reverse_longer_names(monkeypatch):
    tried = []
    monkeypatch.setattr(rf.oa, "find_author", lambda n, ids: tried.append(n))
    monkeypatch.setattr(rf.oa, "find_author_loosely", lambda n, ids: None)
    assert rf.lookup("Cabral Jean Pierre", "UChicago Booth")["found"] is False
    assert tried == ["Cabral Jean Pierre"]


def test_lookup_falls_back_to_loose_search_and_takes_its_spelling(monkeypatch):
    loose_tried = []
    monkeypatch.setattr(rf.oa, "find_author", lambda n, ids: None)

    def fake_loose(name, ids):
        loose_tried.append(name)
        return {"id": "A1", "orcid": None, "display_name": "Danyang Zhuo"}

    monkeypatch.setattr(rf.oa, "find_author_loosely", fake_loose)
    monkeypatch.setattr(rf.oa, "recent_papers_at", lambda *a: (5, 6))
    info = rf.lookup("Dan Zhuo", "Duke Computer Science")
    # the reversed retry ("Zhuo Dan") must not leak into the loose search
    assert loose_tried == ["Dan Zhuo"]
    assert info["found"] and info["name"] == "Danyang Zhuo" and info["loose"]


def test_title_overlap_ignores_case_and_punctuation():
    stored = ["Deep Learning: A Review", "Some other paper about things"]
    theirs = ["deep learning - a review", "Unrelated work on topics here"]
    assert rf.title_overlap(stored, theirs) == 1


def test_title_overlap_ignores_very_short_titles():
    assert rf.title_overlap(["Editorial"], ["Editorial"]) == 0


def test_listed_name_finds_initials_in_other_lists_of_the_school():
    assert (
        rf.listed_name("D. Katabi", [], ["Dina Katabi", "Jim Smith"]) == "Dina Katabi"
    )


def test_listed_name_merges_spellings_of_one_person():
    pool = ["Christopher D. Manning", "Christopher Manning"]
    assert rf.listed_name("C. Manning", [], pool) == "Christopher D. Manning"


def test_listed_name_initials_fitting_two_people_is_none():
    assert rf.listed_name("J. Wang", [], ["Jing Wang", "James Wang"]) is None


def test_listed_name_full_name_ignores_school_lists():
    assert rf.listed_name("Jing Wang", [], ["Jing Wang", "Jing Wang Li"]) == "Jing Wang"


def _listing(name, label):
    return SimpleNamespace(name=name, affiliation=label)


def test_same_professor_on_two_lists_of_one_school_is_listed_twice():
    # "L. Kaelbling" (MIT CS) next to the checked "Leslie Kaelbling" (MIT)
    assert rf.listed_twice(
        "Leslie Kaelbling", "MIT CS", _listing("Leslie Kaelbling", "MIT")
    )


def test_same_profile_but_different_name_is_not_listed_twice():
    # the profile was matched to the wrong person: review, don't delete
    assert not rf.listed_twice(
        "Paul Smith", "MIT CS", _listing("Leslie Kaelbling", "MIT")
    )


def test_same_name_at_another_school_is_not_listed_twice():
    assert not rf.listed_twice(
        "Leslie Kaelbling", "Stanford CS", _listing("Leslie Kaelbling", "MIT")
    )


def test_unknown_school_is_never_listed_twice():
    assert not rf.listed_twice(
        "Leslie Kaelbling", None, _listing("Leslie Kaelbling", None)
    )


def test_loose_match_counts_only_when_confirmed_at_the_school(monkeypatch):
    monkeypatch.setattr(rf.oa, "find_author", lambda n, ids: None)
    monkeypatch.setattr(
        rf.oa,
        "find_author_loosely",
        lambda n, ids: {"id": "A1", "orcid": None, "display_name": "Karen A. Matthews"},
    )
    monkeypatch.setattr(rf.oa, "recent_papers_at", lambda *a: (0, 1))  # unconfirmed
    info = rf.lookup("K. Matthews", "UT Austin Neuroscience")
    assert info["found"] is False
    assert "not confirmed" in info["why"]


def test_missing_step_skips_names_an_earlier_run_logged(tmp_path):
    log = tmp_path / "missing.jsonl"
    log.write_text(
        '{"label": "MIT CS", "listed": "Ada Lovelace", "action": "skip"}\n'
        "not json\n"
        '{"id": 5, "stored": "B. Row", "action": "update"}\n'
    )
    assert rf._already_reported(str(log)) == {("MIT CS", "Ada Lovelace")}
    assert rf._already_reported(str(tmp_path / "none.jsonl")) == set()
    assert rf._already_reported("") == set()


def test_missing_step_keeps_the_listed_name_order():
    # the swapped-order retry found "Lubin Philip"; the list already had it right
    assert (
        rf._listed_or_found("Philip Lubin", {"name": "Lubin Philip", "loose": False})
        == "Philip Lubin"
    )
    assert (
        rf._listed_or_found("Philip Lubin (UCSB)", {"name": "x", "loose": False})
        == "Philip Lubin"
    )
    # an odd spelling on the list takes the OpenAlex one
    assert (
        rf._listed_or_found("S. Nader", {"name": "Nader Sehatbakhsh", "loose": True})
        == "Nader Sehatbakhsh"
    )


def test_missing_step_sees_people_stored_surname_first():
    in_app = ["He Kai-ming", "Shang Jing-bo", "Nathaniel Hendren", "Ada Lovelace"]
    assert rf._in_app(in_app, "Kaiming He")
    assert rf._in_app(in_app, "Jingbo Shang")
    assert rf._in_app(in_app, "Nathaniel Hendren")
    assert not rf._in_app(in_app, "Kaiming Zhang")
    assert not rf._in_app(in_app, "Grace Hopper")


def _moved_lookup(monkeypatch, author):
    monkeypatch.setattr(rf.oa, "find_author", lambda n, ids: author)
    monkeypatch.setattr(rf.oa, "recent_papers_at", lambda *a: (0, 8))
    monkeypatch.setattr(rf.orcid, "current_employers", lambda o: ["Oakland University"])
    return rf.lookup("Amartya Sen", "Harvard Economics")


def test_clear_move_still_hides(monkeypatch):
    info = _moved_lookup(monkeypatch, {"id": "A1", "orcid": "x", "namesakes": 0})
    assert info["status"] == "moved"


def test_shared_name_is_never_called_moved(monkeypatch):
    info = _moved_lookup(monkeypatch, {"id": "A1", "orcid": "x", "namesakes": 2})
    assert info["status"] == "unconfirmed"


def test_openalex_still_at_school_is_never_called_moved(monkeypatch):
    # live case: Amartya Sen's profile carries another person's ORCID
    harvard = {"id": "https://openalex.org/I136199984"}
    author = {"id": "A1", "orcid": "x", "last_known_institutions": [harvard]}
    assert _moved_lookup(monkeypatch, author)["status"] == "unconfirmed"
