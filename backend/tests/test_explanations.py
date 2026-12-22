"""Parsing Claude's explanation text into a clean summary plus a breakdown."""

from app.services.claude import strip_markdown
from app.services.explanations import _parse_explanation_response

# Shapes seen live on 2026-12-21 (bold markers, a "Breakdown:" header, acronyms).
BOLD = """Professor Kosuke Imai is a strong match because his work on **causal inference** in political science matches your interest in CATE estimation.

**Breakdown:**
- **Topic Alignment:** High - Imai's MIT and Harvard work centers on causal inference in politics.
- **Paper Relevance:** Medium - His RCT papers cover experimental design.
- **Research Fit:** High - Both use Bayesian methods."""

TRUNCATED = """Dr. Smith studies RNA-seq methods for single cells. Her lab builds open source tools and"""


def test_markdown_and_header_removed_from_summary():
    explanation, breakdown = _parse_explanation_response(BOLD)
    assert "**" not in explanation
    assert "Breakdown" not in explanation
    assert explanation.startswith("Professor Kosuke Imai is a strong match")


def test_breakdown_keeps_original_case():
    _, breakdown = _parse_explanation_response(BOLD)
    assert breakdown["topic_alignment"] == {
        "level": "High",
        "reason": "Imai's MIT and Harvard work centers on causal inference in politics.",
    }
    assert breakdown["paper_relevance"]["level"] == "Medium"
    assert breakdown["paper_relevance"]["reason"].startswith("His RCT papers")
    assert breakdown["research_fit"]["reason"] == "Both use Bayesian methods."


def test_untruncated_text_kept_as_is():
    # without stop_reason == "max_tokens" there is no reason to cut anything
    explanation, breakdown = _parse_explanation_response(TRUNCATED)
    assert explanation == TRUNCATED
    assert breakdown is None


def test_strip_markdown_for_cv_summary():
    raw = "**Research Interest Summary:**\n\n## Areas\n- **Causal inference** and *ML*"
    assert (
        strip_markdown(raw)
        == "Research Interest Summary:\n\nAreas\nCausal inference and ML"
    )


def test_complete_reply_not_trimmed_even_without_final_period():
    raw = 'Dr. Smith studies causal methods. She leads the "Causal Lab."'
    explanation, _ = _parse_explanation_response(raw)
    assert explanation == raw
    raw2 = "Prof. Lee works on vision (e.g. NeRF and 3D reconstruction)"
    assert _parse_explanation_response(raw2)[0] == raw2


def test_truncated_flag_trims_to_last_sentence():
    explanation, _ = _parse_explanation_response(TRUNCATED, truncated=True)
    assert explanation == "Dr. Smith studies RNA-seq methods for single cells."


def test_level_on_line_after_key_goes_to_breakdown_not_summary():
    raw = "Strong match.\n\nTopic Alignment:\nHigh - both do RL.\nResearch Fit: Low - different methods."
    explanation, breakdown = _parse_explanation_response(raw)
    assert explanation == "Strong match."
    assert breakdown["topic_alignment"] == {"level": "High", "reason": "Both do RL."}
    assert breakdown["research_fit"]["level"] == "Low"


def test_truncated_reply_keeps_complete_last_sentence():
    raw = "A is good. B is better. C is best.\n- Research Fit: High - The prof"
    explanation, _ = _parse_explanation_response(raw, truncated=True)
    assert explanation == "A is good. B is better. C is best."


def test_numbered_breakdown_lines_parsed():
    raw = "Strong fit.\n1. Topic Alignment: High - both RL.\n2) Paper Relevance: Medium - some overlap."
    explanation, breakdown = _parse_explanation_response(raw)
    assert explanation == "Strong fit."
    assert breakdown["topic_alignment"]["level"] == "High"
    assert breakdown["paper_relevance"]["level"] == "Medium"
