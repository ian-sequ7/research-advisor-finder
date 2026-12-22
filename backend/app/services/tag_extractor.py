import logging
import re

from app.services.claude import CLAUDE_MODEL, claude_client, NO_THINKING, first_text

logger = logging.getLogger(__name__)

# "1." "2)" "-" "•" "*" list markers; digits that start a tag ("3D Vision") are kept
_LIST_MARKER = re.compile(r"^\s*(?:\d+[.)]|[-•*])\s*")
_SMALL_WORDS = {"a", "an", "and", "for", "in", "of", "on", "the", "to", "with"}


def _case_word(word: str, first: bool) -> str:
    # only all-lowercase words are changed, so "RNA-seq", "AI" and "fMRI" stay as written
    if not word.islower() or (word in _SMALL_WORDS and not first):
        return word
    return word[:1].upper() + word[1:]


def clean_tags(raw_text: str) -> list[str]:
    """One tag per line, list markers removed, case-insensitive duplicates dropped."""
    tags, seen = [], set()
    for line in raw_text.split("\n"):
        words = _LIST_MARKER.sub("", line).strip().split()
        tag = " ".join(_case_word(w, i == 0) for i, w in enumerate(words))
        if tag and tag.lower() not in seen:
            seen.add(tag.lower())
            tags.append(tag)
    return tags


def extract_research_tags(papers: list) -> list[str] | None:
    """Tags for a faculty member, [] if there is nothing to tag, None if the call failed."""
    if not papers:
        return []

    try:
        client = claude_client()

        paper_summaries = []
        for paper in papers[:10]:
            title = (
                paper.get("title")
                if isinstance(paper, dict)
                else getattr(paper, "title", None)
            )
            abstract = (
                paper.get("abstract")
                if isinstance(paper, dict)
                else getattr(paper, "abstract", None)
            )

            if not title:
                continue

            summary = f"- {title}"
            if abstract:
                truncated_abstract = abstract[:300]
                if len(abstract) > 300:
                    truncated_abstract += "..."
                summary += f"\n  Abstract: {truncated_abstract}"

            paper_summaries.append(summary)

        if not paper_summaries:
            return []

        paper_text = "\n\n".join(paper_summaries)

        prompt = f"""Based on these research papers, extract exactly 3-5 research area tags that describe the main topics.

Papers:
{paper_text}

Requirements:
- Provide exactly 3-5 tags
- Tags should be specific research areas (e.g., "Natural Language Processing", "Computer Vision")
- Avoid overly narrow tags (e.g., prefer "Neural Networks" over "BERT fine-tuning")
- Avoid overly broad tags (e.g., prefer "Machine Learning" over "Computer Science")
- Return ONLY the tags, one per line, no numbering or extra text
"""

        response = client.messages.create(
            model=CLAUDE_MODEL,
            thinking=NO_THINKING,
            max_tokens=150,
            messages=[{"role": "user", "content": prompt}],
        )

        return clean_tags(first_text(response))

    except Exception as e:
        logger.warning("failed extracting research tags: %s", type(e).__name__)
        return None
