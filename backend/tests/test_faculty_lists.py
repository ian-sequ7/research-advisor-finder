"""School lists that share a department key are merged, never overwritten."""

import importlib
import pathlib
import sys

SCRIPTS = pathlib.Path(__file__).parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from faculty_lists import merge_lists  # noqa: E402

LIST_MODULES = sorted(p.stem for p in (SCRIPTS / "faculty_lists").glob("*_faculty.py"))


def test_merge_keeps_every_name_once_in_order():
    a = {"MIT Economics": ["Angrist", "Abadie"], "MIT Physics": ["X"]}
    b = {"MIT Economics": ["Abadie", "Acemoglu"]}
    assert merge_lists(a, b) == {
        "MIT Economics": ["Angrist", "Abadie", "Acemoglu"],
        "MIT Physics": ["X"],
    }


def test_merge_does_not_mutate_inputs():
    a = {"K": ["x"]}
    merge_lists(a, {"K": ["y"]})
    assert a == {"K": ["x"]}


def test_all_real_lists_merge_without_losing_anyone():
    dicts = []
    for name in LIST_MODULES:
        mod = importlib.import_module(f"faculty_lists.{name}")
        dicts += [
            v
            for k, v in vars(mod).items()
            if k.endswith("_FACULTY") and isinstance(v, dict)
        ]
    assert len(dicts) >= 31
    merged = merge_lists(*dicts)
    for d in dicts:
        for key, names in d.items():
            assert set(names) <= set(merged[key]), key


def test_penn_state_dropped():
    from faculty_lists.materials_faculty import MATERIALS_FACULTY

    assert not any("Penn State" in k for k in MATERIALS_FACULTY)


def test_fetch_script_merges_instead_of_update():
    src = (SCRIPTS / "fetch_faculty.py").read_text()
    assert "FACULTY_BY_SCHOOL.update(" not in src
    assert "faculty_to_fetch.update(" not in src
