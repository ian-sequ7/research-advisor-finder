"""Shared Claude settings so the model can change in one place (or via the CLAUDE_MODEL env var)."""

import os
import re

from anthropic import Anthropic

from app.errors import ANTHROPIC_TIMEOUT, AIResponseError

# claude-sonnet-4-20250514 was retired on 2026-06-15; every call to it failed.
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")

# Sonnet 5.5 thinks by default, which would eat these calls' small max_tokens limits.
# "between_tools" turns thinking off ({"type": "disabled"} is rejected on Sonnet 5.5).
NO_THINKING = {"type": "between_tools"}


def claude_client() -> Anthropic:
    """One place for the key and the timeout (SDK retries twice on its own)."""
    return Anthropic(
        api_key=os.environ.get("ANTHROPIC_API_KEY"), timeout=ANTHROPIC_TIMEOUT
    )


def first_text(response) -> str:
    """Text of the first text block, skipping any non-text blocks."""
    for block in response.content:
        if getattr(block, "type", None) == "text":
            return block.text
    raise AIResponseError(
        f"no text block in Claude response (stop_reason={response.stop_reason})"
    )


def strip_markdown(text: str) -> str:
    """Plain text for the UI: drop heading marks, bullets and bold/italic markers."""
    lines = []
    for line in text.split("\n"):
        line = re.sub(r"^\s*(#{1,6}\s+|[-*•]\s+)", "", line)
        line = re.sub(
            r"\*\*(.+?)\*\*|\*(.+?)\*", lambda m: m.group(1) or m.group(2), line
        )
        lines.append(line.replace("**", "").rstrip())
    return "\n".join(lines).strip()
