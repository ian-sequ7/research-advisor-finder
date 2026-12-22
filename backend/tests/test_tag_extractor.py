"""Tag text keeps digits and acronyms; a failed call is distinguishable from 'no tags'."""

from types import SimpleNamespace

import anthropic
import httpx

from app.services import tag_extractor
from app.services.tag_extractor import clean_tags

PAPERS = [{"title": "A paper", "abstract": "Text"}]


def test_leading_digits_kept():
    assert clean_tags("3D Reconstruction\n2D Materials") == [
        "3D Reconstruction",
        "2D Materials",
    ]


def test_acronyms_and_mixed_case_kept():
    assert clean_tags("RNA-seq Analysis\nAI Safety\nfMRI") == [
        "RNA-seq Analysis",
        "AI Safety",
        "fMRI",  # words with any capital are left as written
    ]


def test_list_markers_and_case_dupes_removed():
    raw = "1. computer vision\n2) Robotics\n- robotics\n• theory of computation\n* \n"
    assert clean_tags(raw) == [
        "Computer Vision",
        "Robotics",
        "Theory of Computation",
    ]


def _client(text=None, exc=None):
    def create(**kw):
        if exc:
            raise exc
        return SimpleNamespace(
            content=[SimpleNamespace(type="text", text=text)], stop_reason="end_turn"
        )

    return SimpleNamespace(messages=SimpleNamespace(create=create))


def test_failure_returns_none_so_the_row_is_retried(monkeypatch):
    exc = anthropic.APITimeoutError(request=httpx.Request("POST", "https://x.test"))
    monkeypatch.setattr(tag_extractor, "claude_client", lambda: _client(exc=exc))
    assert tag_extractor.extract_research_tags(PAPERS) is None


def test_success_returns_tags(monkeypatch):
    monkeypatch.setattr(
        tag_extractor, "claude_client", lambda: _client("3D Vision\nRobotics")
    )
    assert tag_extractor.extract_research_tags(PAPERS) == ["3D Vision", "Robotics"]


def test_populate_script_leaves_failures_null():
    src = (
        __import__("pathlib").Path(__file__).parents[1] / "scripts" / "populate_tags.py"
    ).read_text()
    assert "if tags is None" in src
