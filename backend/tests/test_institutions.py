"""University filter chips map to the affiliation labels stored in the database."""

import re
from pathlib import Path

import pytest

from app.schemas import FacultyResponse
from app.services import institutions
from app.services.search import _build_university_filter

ROOT = Path(__file__).resolve().parents[2]
LABELS = (
    (Path(__file__).parent / "fixtures" / "affiliations.txt").read_text().splitlines()
)


def _ui_chips() -> list[str]:
    """The chip list the frontend actually sends (frontend/components/Filters.tsx)."""
    src = (ROOT / "frontend" / "components" / "Filters.tsx").read_text()
    block = re.search(r"const UNIVERSITIES = \[(.*?)\];", src, re.S).group(1)
    return re.findall(r'"([^"]+)"', block)


def test_every_label_maps_to_exactly_one_chip():
    chips = _ui_chips()
    problems = {}
    for label in LABELS:
        if label in institutions.UNLISTED:
            continue
        hits = [c for c in chips if institutions.label_matches(label, c)]
        if len(hits) != 1:
            problems[label] = hits
    assert problems == {}


def test_known_misses_now_match():
    assert institutions.label_matches("UC Berkeley CS", "Berkeley")
    assert institutions.label_matches("UC Berkeley", "Berkeley")
    assert institutions.label_matches("Georgia_Tech_ECE", "Georgia Tech")
    assert institutions.label_matches("UT_Austin_Stats_DS", "UT Austin")
    assert institutions.label_matches("UMaryland CS", "Maryland")
    assert institutions.label_matches("University of Michigan BME", "UMich")


def test_uw_is_washington_not_wisconsin():
    assert institutions.label_matches("UW", "UW")
    assert institutions.label_matches("UW CS", "UW")
    assert institutions.label_matches("UW_ECE", "UW")
    assert not institutions.label_matches("UWisconsin CS", "UW")
    assert institutions.label_matches("UWisconsin CS", "Wisconsin")


def test_unknown_chip_falls_back_to_plain_prefix():
    assert institutions.prefixes_for("Some New School") == ("Some New School",)


def test_sql_filter_uses_bind_params_and_escapes():
    params: dict = {}
    sql = _build_university_filter(["Georgia Tech", "100%_evil"], params)
    assert "Georgia" not in sql and "evil" not in sql  # values never pasted into SQL
    assert r"Georgia\_Tech%" in params.values()
    assert r"100\%\_evil%" in params.values()


@pytest.mark.parametrize(
    "raw, shown",
    [
        ("Johns_Hopkins_Biostatistics", "Johns Hopkins Biostatistics"),
        ("MIT_EECS", "MIT EECS"),
        ("Stanford CS", "Stanford CS"),
        (None, None),
    ],
)
def test_affiliation_shown_without_underscores(raw, shown):
    f = FacultyResponse(
        id=1,
        name="X",
        affiliation=raw,
        h_index=1,
        paper_count=1,
        semantic_scholar_id="1",
    )
    assert f.affiliation == shown
