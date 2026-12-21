"""Shared Claude settings so the model can change in one place (or via the CLAUDE_MODEL env var)."""
import os

# claude-sonnet-4-20250514 was retired on 2026-06-15; every call to it failed.
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")

# Sonnet 5.5 thinks by default, which would eat these calls' small max_tokens limits.
# "between_tools" turns thinking off ({"type": "disabled"} is rejected on Sonnet 5.5).
NO_THINKING = {"type": "between_tools"}


def first_text(response) -> str:
    """Text of the first text block, skipping any non-text blocks."""
    for block in response.content:
        if getattr(block, "type", None) == "text":
            return block.text
    raise ValueError(f"no text block in Claude response (stop_reason={response.stop_reason})")
