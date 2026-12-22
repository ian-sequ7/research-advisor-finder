"""Explore routes only change session state after a round succeeds."""

from types import SimpleNamespace

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.database import get_db
from app.limiter import limiter
from app.routers import explore as route
from app.services import explorer


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(explorer, "_sessions", {})
    limiter.reset()
    app = FastAPI()
    app.state.limiter = limiter
    app.include_router(route.router, prefix="/api/explore")
    app.dependency_overrides[get_db] = lambda: None
    monkeypatch.setattr(route, "_get_faculty_names", lambda papers, db: {})
    return TestClient(app)


def _paper(i):
    return SimpleNamespace(
        id=i, title="t", abstract="a", year=2024, venue="v", faculty_id=None
    )


def test_start_without_papers_leaves_no_session(client, monkeypatch):
    monkeypatch.setattr(route, "get_diverse_papers", lambda *a, **k: [])
    res = client.post("/api/explore/start", json={"initial_interest": "nothing here"})
    assert res.status_code == 404
    assert explorer._sessions == {}


def test_failed_round_does_not_use_up_a_round(client, monkeypatch):
    session = explorer.create_session("robots", owner="testclient")
    monkeypatch.setattr(
        route,
        "extract_preferences_and_refine",
        lambda s, r: {
            "liked": ["x"],
            "disliked": [],
            "curious": [],
            "refined_query": r,
        },
    )
    monkeypatch.setattr(route, "get_similar_papers", lambda *a, **k: [])
    body = {"session_id": session.session_id, "response": "more RL please"}
    for _ in range(3):
        assert client.post("/api/explore/respond", json=body).status_code == 404
    assert session.rounds == 0
    assert session.conversation == []
    assert session.preferences["liked"] == []

    monkeypatch.setattr(route, "get_similar_papers", lambda *a, **k: [_paper(1)])
    assert client.post("/api/explore/respond", json=body).status_code == 200
    assert session.rounds == 1
    assert session.shown_paper_ids == [1]
