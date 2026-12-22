"""Faculty-list labels -> OpenAlex institution IDs, and names, including nicknames."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))

import names  # noqa: E402
import schools  # noqa: E402

FIXTURE = pathlib.Path(__file__).parent / "fixtures" / "affiliations.txt"


def test_every_prod_label_maps_to_a_school_except_penn_state():
    labels = [line.strip() for line in FIXTURE.read_text().splitlines() if line.strip()]
    unmapped = [lab for lab in labels if not schools.institution_ids(lab)]
    assert unmapped == ["Penn State Materials Science"]


def test_longest_prefix_wins():
    assert schools.institution_ids("Penn State Materials Science") == []
    assert schools.institution_ids("Penn_Biostatistics") == ["I79576946"]
    assert schools.institution_ids("UC San Diego Bioengineering") == ["I36258959"]
    assert schools.institution_ids("UCSD Physics") == ["I36258959"]
    assert schools.institution_ids("Georgia_Tech_ECE") == ["I130701444"]
    assert schools.institution_ids("Georgia Tech/Emory BME") == [
        "I130701444",
        "I150468666",
    ]


def test_prefix_needs_a_whole_word():
    assert schools.institution_ids("MITx Online") == []
    assert schools.institution_ids(None) == []
    assert schools.institution_ids("UT Austin") == ["I86519309"]


def test_orcid_org_names_the_school():
    assert schools.names_school(
        "Harvard T.H. Chan School of Public Health", "Harvard_Biostatistics"
    )
    assert schools.names_school("University of California, Los Angeles", "UCLA English")
    assert schools.names_school("Leland Stanford Junior University", "Stanford EE")
    assert schools.names_school("University of California San Diego", "UCSD ECE")
    assert not schools.names_school("Michigan State University", "UMich Economics")
    assert not schools.names_school("University of British Columbia", "Columbia CS")
    assert not schools.names_school(
        "Indian Institute of Science Bangalore", "Rutgers CS"
    )
    assert not schools.names_school(
        "Harvard University", "Penn State Materials Science"
    )


def test_nicknames_match_full_first_names():
    assert names.names_match("William H. Dow", "Will Dow")
    assert names.names_match("Greg Durrett", "Gregory Durrett")
    assert names.names_match("Ken Gall", "Kenneth Gall")
    assert not names.names_match("William Dow", "Walter Dow")
