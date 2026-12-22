"""Daily AI caps: one IP can't use up the whole site's budget."""

import importlib

import pytest
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

import app.limiter as limiter_mod


@pytest.fixture
def fresh_limiter(monkeypatch):
    monkeypatch.setenv("AI_DAILY_CAP", "5/day")
    monkeypatch.setenv("AI_DAILY_CAP_PER_IP", "2/day")
    mod = importlib.reload(limiter_mod)
    yield mod
    monkeypatch.undo()
    importlib.reload(limiter_mod)


def _client(mod) -> TestClient:
    app = FastAPI()
    app.state.limiter = mod.limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
    app.add_middleware(SlowAPIMiddleware)

    @app.get("/ai")
    @mod.ai_cap
    def ai(request: Request):
        return {"ok": True}

    return TestClient(app)


def _status(client, ip):
    return client.get("/ai", headers={"x-real-ip": ip}).status_code


def test_one_ip_is_capped_before_the_global_budget(fresh_limiter):
    client = _client(fresh_limiter)
    assert [_status(client, "1.1.1.1") for _ in range(3)] == [200, 200, 429]
    # another visitor still gets through
    assert _status(client, "2.2.2.2") == 200


def test_blocked_ip_does_not_eat_the_global_budget(fresh_limiter):
    client = _client(fresh_limiter)
    for _ in range(6):
        _status(client, "1.1.1.1")  # 2 allowed, 4 blocked per-IP
    # global cap is 5: 2 used, so 3 more visitors fit
    assert [_status(client, ip) for ip in ("3.3.3.3", "4.4.4.4", "5.5.5.5")] == [
        200,
        200,
        200,
    ]
    assert _status(client, "6.6.6.6") == 429


def test_defaults():
    assert limiter_mod.AI_DAILY_CAP == "1500/day"
    assert limiter_mod.AI_DAILY_CAP_PER_IP == "200/day"


def test_cost_counts_several_calls(fresh_limiter):
    # a route with cost=2 spends both of this IP's 2/day at once
    # (/explore/finish uses cost=4: one direction call plus three explanations)
    app = FastAPI()
    mod = fresh_limiter
    app.state.limiter = mod.limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
    app.add_middleware(SlowAPIMiddleware)

    @app.get("/one")
    @mod.ai_cap
    def one(request: Request):
        return {}

    @app.get("/two")
    @mod.ai_cap(cost=2)
    def two(request: Request):
        return {}

    client = TestClient(app)
    h = {"x-real-ip": "9.9.9.9"}
    assert client.get("/two", headers=h).status_code == 200
    assert client.get("/one", headers=h).status_code == 429


def test_requests_blocked_per_minute_do_not_spend_daily_budget(fresh_limiter):
    mod = fresh_limiter
    app = FastAPI()
    app.state.limiter = mod.limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
    app.add_middleware(SlowAPIMiddleware)

    @app.get("/ai")
    @mod.ai_cap
    @mod.limiter.limit("1/minute")
    def ai(request: Request):
        return {}

    @app.get("/other")  # shares the per-IP daily budget (2/day in this fixture)
    @mod.ai_cap
    def other(request: Request):
        return {}

    client = TestClient(app)
    h = {"x-real-ip": "7.7.7.7"}
    assert [client.get("/ai", headers=h).status_code for _ in range(3)] == [
        200,
        429,
        429,
    ]
    # only the allowed call was charged, so one daily call is left
    assert client.get("/other", headers=h).status_code == 200


def test_routes_register_per_minute_limit_before_daily_caps():
    import pathlib
    import re

    routers = pathlib.Path(__file__).parents[1] / "app" / "routers"
    for f in routers.glob("*.py"):
        src = f.read_text()
        # every @ai_cap must sit ABOVE @limiter.limit (decorators register bottom-up)
        assert not re.search(r"@limiter\.limit\([^)]*\)\n@ai_cap", src), f.name
