"""Explore: tolerant JSON parsing, no error text leaks, bounded session memory."""

from datetime import datetime, timedelta
from types import SimpleNamespace

import anthropic
import httpx
import pytest

from app.services import explorer


def _reply(text):
    return SimpleNamespace(
        content=[SimpleNamespace(type="text", text=text)], stop_reason="end_turn"
    )


class _FakeClient:
    def __init__(self, reply=None, exc=None):
        self.messages = SimpleNamespace(create=self._create)
        self._reply, self._exc = reply, exc

    def _create(self, **kw):
        if self._exc:
            raise self._exc
        return _reply(self._reply)


@pytest.mark.parametrize(
    "raw",
    [
        '{"title": "T", "description": "D"}',
        '```json\n{"title": "T", "description": "D"}\n```',
        'Here is the JSON:\n{"title": "T", "description": "D"}\nHope it helps.',
    ],
)
def test_parse_json_accepts_fences_and_prose(raw):
    assert explorer._parse_json(raw) == {"title": "T", "description": "D"}


def test_parse_json_rejects_garbage():
    with pytest.raises(ValueError):
        explorer._parse_json("no json here")


def test_fenced_preferences_reply_is_used_not_discarded(monkeypatch):
    fenced = '```json\n{"liked": ["RL"], "disliked": [], "curious": ["robots"], "refined_query": "robot RL", "is_converged": false, "convergence_reason": "x"}\n```'
    monkeypatch.setattr(explorer, "claude_client", lambda: _FakeClient(fenced))
    session = explorer.ExploreSession(session_id="s", initial_interest="robots")
    result = explorer.extract_preferences_and_refine(session, "I like RL")
    assert result["liked"] == ["RL"]
    assert result["refined_query"] == "robot RL"


def test_api_error_falls_back_without_leaking_error_text(monkeypatch):
    exc = anthropic.APITimeoutError(request=httpx.Request("POST", "https://x.test"))
    monkeypatch.setattr(explorer, "claude_client", lambda: _FakeClient(exc=exc))
    session = explorer.ExploreSession(session_id="s", initial_interest="robots")
    result = explorer.extract_preferences_and_refine(session, "I like RL")
    assert result["refined_query"] == "I like RL"
    text = str(result).lower()
    assert "timed out" not in text and "error" not in text


def test_wrong_types_in_reply_are_ignored(monkeypatch):
    bad = '{"liked": "RL", "curious": [1, "robots"], "refined_query": 5}'
    monkeypatch.setattr(explorer, "claude_client", lambda: _FakeClient(bad))
    session = explorer.ExploreSession(session_id="s", initial_interest="robots")
    result = explorer.extract_preferences_and_refine(session, "I like RL")
    assert result["liked"] == []
    assert result["curious"] == ["robots"]
    assert result["refined_query"] == "I like RL"


def test_full_store_refuses_new_sessions_instead_of_evicting_live_ones(monkeypatch):
    monkeypatch.setattr(explorer, "_sessions", {})
    old = explorer.create_session("old", owner="ip-old")
    old.created_at = datetime.now() - explorer.SESSION_TTL - timedelta(seconds=1)
    live = [
        explorer.create_session(f"s{i}", owner=f"ip{i}")
        for i in range(explorer.MAX_SESSIONS - 1)
    ]
    # the expired one is swept to make room, so this still fits
    explorer.create_session("fits", owner="ip-new")
    assert old.session_id not in explorer._sessions
    with pytest.raises(explorer.SessionStoreFull):
        explorer.create_session("one too many", owner="ip-late")
    assert all(s.session_id in explorer._sessions for s in live)


def test_one_owner_holds_at_most_a_few_sessions(monkeypatch):
    monkeypatch.setattr(explorer, "_sessions", {})
    other = explorer.create_session("someone else", owner="ip-b")
    mine = [explorer.create_session(f"m{i}", owner="ip-a") for i in range(5)]
    held = [s for s in explorer._sessions.values() if s.owner == "ip-a"]
    assert len(held) == explorer.MAX_SESSIONS_PER_OWNER
    # the owner's newest sessions survive; nobody else is touched
    assert [s.session_id for s in held] == [
        m.session_id for m in mine[-explorer.MAX_SESSIONS_PER_OWNER :]
    ]
    assert other.session_id in explorer._sessions


def test_round_limit():
    s = explorer.ExploreSession(session_id="s", initial_interest="x")
    s.rounds = explorer.MAX_ROUNDS - 1
    assert not explorer.round_limit_reached(s)
    s.rounds = explorer.MAX_ROUNDS
    assert explorer.round_limit_reached(s)
