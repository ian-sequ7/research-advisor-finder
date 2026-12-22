import json
import logging
import uuid
import threading
from datetime import datetime, timedelta
from dataclasses import dataclass, field
from typing import Optional

import anthropic
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.services.embeddings import get_embedding
from app.errors import AIResponseError
from app.services.claude import (
    CLAUDE_MODEL,
    NO_THINKING,
    claude_client,
    first_text,
    strip_markdown,
)
from app.models import Paper

logger = logging.getLogger(__name__)

DEFAULT_PAPERS_PER_ROUND = 4
PAPER_DIVERSITY_MULTIPLIER = 3
DEFAULT_FACULTY_MATCHES = 3
PREFERENCE_EXTRACTION_MAX_TOKENS = 500
DIRECTION_SYNTHESIS_MAX_TOKENS = 300
FACULTY_EXPLANATION_MAX_TOKENS = 100

_sessions: dict[str, "ExploreSession"] = {}
_sessions_lock = threading.Lock()

SESSION_TTL = timedelta(hours=1)
# Sessions live in this process's memory; cap them so a burst of /start calls can't grow it forever.
MAX_SESSIONS = 500
# Live sessions one visitor (IP) may hold; opening another drops their own oldest.
MAX_SESSIONS_PER_OWNER = 3
# Each round is a paid Claude call; after this many, the user should finish.
MAX_ROUNDS = 8

# What a Claude call can fail with; Explore falls back to plain defaults on any of these.
_CLAUDE_FAILURES = (anthropic.AnthropicError, AIResponseError, ValueError)


class SessionStoreFull(Exception):
    """MAX_SESSIONS live sessions already exist."""


def _parse_json(text: str) -> dict:
    """The JSON object in a Claude reply, even when wrapped in ```json fences or prose."""
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end < start:
        raise ValueError("no JSON object in reply")
    value = json.loads(text[start : end + 1])
    if not isinstance(value, dict):
        raise ValueError("reply JSON is not an object")
    return value


def _str_list(value) -> list[str]:
    return [v for v in value if isinstance(v, str)] if isinstance(value, list) else []


def round_limit_reached(session: "ExploreSession") -> bool:
    return session.rounds >= MAX_ROUNDS


@dataclass
class ExploreSession:
    session_id: str
    initial_interest: str
    shown_paper_ids: list[int] = field(default_factory=list)
    conversation: list[dict] = field(default_factory=list)
    preferences: dict = field(
        default_factory=lambda: {"liked": [], "disliked": [], "curious": []}
    )
    created_at: datetime = field(default_factory=datetime.now)
    owner: str = ""  # client IP that started it
    rounds: int = 0


def create_session(initial_interest: str, owner: str = "") -> ExploreSession:
    session_id = str(uuid.uuid4())
    session = ExploreSession(
        session_id=session_id, initial_interest=initial_interest, owner=owner
    )
    now = datetime.now()
    with _sessions_lock:
        for sid in [
            k for k, v in _sessions.items() if now - v.created_at > SESSION_TTL
        ]:
            del _sessions[sid]
        # dicts keep insertion order, so this lists the owner's sessions oldest first
        own = [k for k, v in _sessions.items() if v.owner == owner]
        for sid in own[: max(0, len(own) - MAX_SESSIONS_PER_OWNER + 1)]:
            del _sessions[sid]
        if len(_sessions) >= MAX_SESSIONS:
            # refuse rather than evict: evicting would cut off someone mid-exploration
            raise SessionStoreFull()
        _sessions[session_id] = session
    return session


def get_session(session_id: str) -> Optional[ExploreSession]:
    with _sessions_lock:
        session = _sessions.get(session_id)
        if session:
            if datetime.now() - session.created_at > SESSION_TTL:
                _sessions.pop(session_id, None)
                return None
        return session


def delete_session(session_id: str) -> None:
    with _sessions_lock:
        _sessions.pop(session_id, None)


def get_diverse_papers(
    db: Session,
    interest: str,
    exclude_ids: list[int],
    limit: int = DEFAULT_PAPERS_PER_ROUND,
) -> list[Paper]:
    query_embedding = get_embedding(interest)

    exclude_clause = ""
    params = {
        "embedding": str(query_embedding),
        "limit": limit * PAPER_DIVERSITY_MULTIPLIER,
    }

    if exclude_ids:
        exclude_clause = "AND id != ALL(:exclude_ids)"
        params["exclude_ids"] = exclude_ids

    results = db.execute(
        text(f"""
            SELECT id, title, abstract, year, venue, faculty_id,
                   1 - (embedding <=> :embedding) as similarity
            FROM papers
            WHERE embedding IS NOT NULL
                AND abstract IS NOT NULL
                AND abstract != ''
                {exclude_clause}
            ORDER BY embedding <=> :embedding
            LIMIT :limit
        """),
        params,
    ).fetchall()

    if not results:
        return []

    diverse_papers = []
    step = max(1, len(results) // limit)
    for i in range(0, len(results), step):
        if len(diverse_papers) >= limit:
            break
        row = results[i]
        paper = db.query(Paper).filter(Paper.id == row.id).first()
        if paper:
            diverse_papers.append(paper)

    return diverse_papers


def get_similar_papers(
    db: Session,
    query: str,
    exclude_ids: list[int],
    limit: int = DEFAULT_PAPERS_PER_ROUND,
) -> list[Paper]:
    query_embedding = get_embedding(query)

    exclude_clause = ""
    params = {"embedding": str(query_embedding), "limit": limit}

    if exclude_ids:
        exclude_clause = "AND id != ALL(:exclude_ids)"
        params["exclude_ids"] = exclude_ids

    results = db.execute(
        text(f"""
            SELECT id
            FROM papers
            WHERE embedding IS NOT NULL
                AND abstract IS NOT NULL
                {exclude_clause}
            ORDER BY embedding <=> :embedding
            LIMIT :limit
        """),
        params,
    ).fetchall()

    paper_ids = [r.id for r in results]
    return db.query(Paper).filter(Paper.id.in_(paper_ids)).all()


def extract_preferences_and_refine(session: ExploreSession, user_response: str) -> dict:
    client = claude_client()

    conv_context = f"Initial interest: {session.initial_interest}\n"
    conv_context += f"Rounds so far: {session.rounds}\n"
    if session.preferences["liked"]:
        conv_context += f"Previously liked: {', '.join(session.preferences['liked'])}\n"
    if session.preferences["curious"]:
        conv_context += (
            f"Previously curious about: {', '.join(session.preferences['curious'])}\n"
        )

    prompt = f"""Analyze this user's response about research papers they were shown.

{conv_context}

User's latest response:
"{user_response}"

Extract:
1. What aspects they LIKED (topics, methods, applications they found interesting)
2. What they DISLIKED or found uninteresting
3. What they're CURIOUS about or want to explore more
4. A refined search query (5-10 keywords) to find papers matching their evolving interests
5. Whether they seem to have CONVERGED on a specific direction (true if consistent interests over 2+ responses)

Respond in this exact JSON format:
{{
    "liked": ["topic1", "topic2"],
    "disliked": ["topic3"],
    "curious": ["aspect1", "aspect2"],
    "refined_query": "keyword1 keyword2 keyword3 specific research terms",
    "is_converged": false,
    "convergence_reason": "why or why not converged"
}}"""

    try:
        response = client.messages.create(
            model=CLAUDE_MODEL,
            thinking=NO_THINKING,
            max_tokens=PREFERENCE_EXTRACTION_MAX_TOKENS,
            messages=[{"role": "user", "content": prompt}],
        )

        reply = _parse_json(first_text(response))
    except _CLAUDE_FAILURES as e:
        logger.warning("preference extraction fell back: %s", type(e).__name__)
        reply = {}

    refined = reply.get("refined_query")
    return {
        "liked": _str_list(reply.get("liked")),
        "disliked": _str_list(reply.get("disliked")),
        "curious": _str_list(reply.get("curious")),
        "refined_query": refined.strip()
        if isinstance(refined, str) and refined.strip()
        else user_response,
        "is_converged": reply.get("is_converged") is True,
    }


def synthesize_direction(session: ExploreSession) -> dict:
    client = claude_client()

    context = f"Initial interest: {session.initial_interest}\n\n"
    context += "Conversation history:\n"
    for msg in session.conversation:
        context += f"- {msg['role']}: {msg['content'][:200]}...\n"

    context += "\nFinal preferences:\n"
    context += f"- Liked: {', '.join(session.preferences['liked'])}\n"
    context += f"- Curious about: {', '.join(session.preferences['curious'])}\n"

    prompt = f"""Based on this research exploration conversation, synthesize the student's research direction.

{context}

Provide:
1. A concise title for their research direction (5-10 words)
2. A 2-3 sentence description of what specifically interests them

Respond in JSON format:
{{
    "title": "Research Direction Title",
    "description": "Description of their specific interests and what they want to explore."
}}"""

    try:
        response = client.messages.create(
            model=CLAUDE_MODEL,
            thinking=NO_THINKING,
            max_tokens=DIRECTION_SYNTHESIS_MAX_TOKENS,
            messages=[{"role": "user", "content": prompt}],
        )

        reply = _parse_json(first_text(response))
    except _CLAUDE_FAILURES as e:
        logger.warning("direction synthesis fell back: %s", type(e).__name__)
        reply = {}

    title, description = reply.get("title"), reply.get("description")
    return {
        "title": title if isinstance(title, str) and title else "Research Direction",
        "description": description
        if isinstance(description, str) and description
        else f"Based on your interest in {session.initial_interest} and exploration of related topics.",
    }


def match_faculty_to_direction(
    db: Session, direction_description: str, limit: int = DEFAULT_FACULTY_MATCHES
) -> list[dict]:
    query_embedding = get_embedding(direction_description)

    results = db.execute(
        text("""
            WITH matched_faculty AS (
                SELECT id, name, affiliation, h_index, paper_count,
                       semantic_scholar_id, research_tags,
                       1 - (embedding <=> :embedding) as similarity
                FROM faculty
                WHERE embedding IS NOT NULL
                ORDER BY embedding <=> :embedding
                LIMIT :limit
            ),
            top_papers AS (
                -- rank only the matched faculty's papers, not the whole table
                SELECT
                    p.faculty_id,
                    p.title,
                    p.citation_count,
                    ROW_NUMBER() OVER (PARTITION BY p.faculty_id ORDER BY p.citation_count DESC NULLS LAST) as rn
                FROM papers p
                WHERE p.faculty_id IN (SELECT id FROM matched_faculty)
            )
            SELECT
                mf.id, mf.name, mf.affiliation, mf.h_index, mf.paper_count,
                mf.semantic_scholar_id, mf.research_tags, mf.similarity,
                tp.title as top_paper_title
            FROM matched_faculty mf
            LEFT JOIN top_papers tp ON mf.id = tp.faculty_id AND tp.rn = 1
        """),
        {"embedding": str(query_embedding), "limit": limit},
    ).fetchall()

    matches = []
    client = claude_client()

    faculty_data = {
        row.id: {
            "name": row.name,
            "affiliation": row.affiliation,
            "h_index": row.h_index,
            "paper_count": row.paper_count,
            "semantic_scholar_id": row.semantic_scholar_id,
            "research_tags": row.research_tags,
            "similarity": row.similarity,
            "top_paper_title": row.top_paper_title,
        }
        for row in results
    }

    for faculty_id, data in faculty_data.items():
        explanation_prompt = f"""In 1-2 sentences, explain why this faculty member matches a student interested in: "{direction_description}"

Faculty: {data["name"]} at {data["affiliation"]}
Research areas: {", ".join(data["research_tags"] or [])}
Top paper: {data["top_paper_title"] if data["top_paper_title"] else "N/A"}"""

        try:
            explanation_response = client.messages.create(
                model=CLAUDE_MODEL,
                thinking=NO_THINKING,
                max_tokens=FACULTY_EXPLANATION_MAX_TOKENS,
                messages=[{"role": "user", "content": explanation_prompt}],
            )
            explanation = strip_markdown(first_text(explanation_response))
        except _CLAUDE_FAILURES as e:
            logger.warning("faculty explanation fell back: %s", type(e).__name__)
            explanation = f"Research focus aligns with {', '.join(data['research_tags'][:3] if data['research_tags'] else ['your interests'])}."

        matches.append(
            {
                "faculty": {
                    "id": faculty_id,
                    "name": data["name"],
                    "affiliation": data["affiliation"],
                    "h_index": data["h_index"],
                    "paper_count": data["paper_count"],
                    "semantic_scholar_id": data["semantic_scholar_id"],
                    "research_tags": data["research_tags"] or [],
                },
                "similarity": float(data["similarity"]),
                "explanation": explanation,
                "key_paper": data["top_paper_title"],
            }
        )

    return matches


def generate_exploration_prompt(papers: list[Paper], round_num: int) -> str:
    if round_num == 0:
        return "Here are some papers spanning different areas related to your interest. Which aspects resonate with you? What draws you to them or what's missing?"
    elif round_num < 3:
        return "Based on your interests, here are more focused papers. What specifically interests you about these? What would you like to explore further?"
    else:
        return "We're narrowing in on your interests. Do any of these capture what you're looking for? Or would you like to see faculty working in this area?"
