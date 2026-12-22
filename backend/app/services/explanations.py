import logging
import re

from app.services.claude import (
    CLAUDE_MODEL,
    claude_client,
    NO_THINKING,
    first_text,
    strip_markdown,
)

logger = logging.getLogger(__name__)

# 400 cut replies off mid-word (seen live); a full reply is about 250-450 tokens.
EXPLANATION_MAX_TOKENS = 700


def generate_explanation(interests: str, faculty_name: str, papers: list[str]) -> dict:
    client = claude_client()
    paper_list = "\n".join(f"- {p}" for p in papers[:5])

    prompt = f"""A prospective PhD student is interested in: {interests}

They matched with Professor {faculty_name}, who has written papers including:
{paper_list}

In 2-3 sentences, explain why this professor might be a good research advisor match. Be specific about the connection between the student's interests and the professor's research.

Also provide a brief breakdown:
- Topic Alignment: [High/Medium/Low] - [1 sentence why]
- Paper Relevance: [High/Medium/Low] - [1 sentence about specific papers]
- Research Fit: [High/Medium/Low] - [1 sentence about methodology/approach fit]"""

    response = client.messages.create(
        model=CLAUDE_MODEL,
        thinking=NO_THINKING,
        max_tokens=EXPLANATION_MAX_TOKENS,
        messages=[{"role": "user", "content": prompt}],
    )

    raw_text = first_text(response)

    explanation, breakdown = _parse_explanation_response(
        raw_text, truncated=response.stop_reason == "max_tokens"
    )

    return {"explanation": explanation, "breakdown": breakdown}


# Breakdown lines start with one of these keys; the level may follow on the same line
# ("Topic Alignment: High - ...") or on the next one ("Topic Alignment:" then "High - ...").
_BREAKDOWN_KEYS = {
    "topic_alignment": re.compile(r"^topic\s*alignment\b[:\s]*(.*)$", re.IGNORECASE),
    "paper_relevance": re.compile(r"^paper\s*relevance\b[:\s]*(.*)$", re.IGNORECASE),
    "research_fit": re.compile(r"^research\s*fit\b[:\s]*(.*)$", re.IGNORECASE),
}
_LEVEL = re.compile(r"^\[?(high|medium|low)\]?[:\s\-]*(.*)$", re.IGNORECASE)
# header lines Claude sometimes adds before the breakdown ("Breakdown:", "Brief breakdown:")
_HEADER = re.compile(r"^(brief\s+)?breakdown:?$", re.IGNORECASE)


_ENDS_SENTENCE = re.compile(r"[.!?][\"')\]]*$")
# "1." / "2)" list markers, which strip_markdown leaves in place
_NUMBERED = re.compile(r"^\d+[.)]\s+")


def _end_at_full_sentence(text: str) -> str:
    """Cut a reply that hit max_tokens back to its last complete sentence."""
    if _ENDS_SENTENCE.search(text):
        return text
    cut = max(text.rfind(p + " ") for p in ".!?")
    return text[: cut + 1] if cut > 0 else text


def _level_entry(text: str) -> dict | None:
    match = _LEVEL.match(text)
    if not match:
        return None
    # slice from the original text so names and acronyms keep their case
    reason = re.sub(r"^[\-\s]+", "", match.group(2).strip())
    return {
        "level": match.group(1).capitalize(),
        "reason": reason[:1].upper() + reason[1:],
    }


def _parse_explanation_response(
    raw_text: str, truncated: bool = False
) -> tuple[str, dict | None]:
    try:
        explanation_lines = []
        breakdown = {}
        pending_key = None  # key seen on its own line, level expected next

        for line in strip_markdown(raw_text).split("\n"):
            line = _NUMBERED.sub("", line.strip())
            if not line or _HEADER.match(line):
                continue

            if pending_key:
                entry = _level_entry(line)
                key, pending_key = pending_key, None
                if entry:
                    breakdown[key] = entry
                    continue

            for key, pattern in _BREAKDOWN_KEYS.items():
                match = pattern.match(line)
                if match:
                    rest = match.group(1).strip()
                    entry = _level_entry(rest)
                    if entry:
                        breakdown[key] = entry
                    elif not rest:
                        pending_key = key
                    break  # breakdown lines never go into the summary
            else:
                explanation_lines.append(line)

        explanation = " ".join(explanation_lines).strip()
        if truncated:
            explanation = _end_at_full_sentence(explanation)
        return explanation, breakdown or None

    except Exception as e:
        logger.warning("failed parsing explanation response: %s", type(e).__name__)
        return raw_text.strip(), None


def generate_explanation_simple(
    interests: str, faculty_name: str, papers: list[str]
) -> str:
    result = generate_explanation(interests, faculty_name, papers)
    return result["explanation"]
