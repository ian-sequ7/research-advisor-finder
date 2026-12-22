"""Upstream AI failures become a clean 502 instead of a bare 500."""

import anthropic
import httpx
import openai
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.errors import AI_UNAVAILABLE, AIResponseError, register_ai_error_handlers

_REQ = httpx.Request("POST", "https://api.example.test")


def _client(exc: Exception) -> TestClient:
    app = FastAPI()
    register_ai_error_handlers(app)

    @app.get("/boom")
    def boom():
        raise exc

    return TestClient(app, raise_server_exceptions=False)


def _assert_502(exc: Exception):
    res = _client(exc).get("/boom")
    assert res.status_code == 502
    assert res.json() == {"detail": AI_UNAVAILABLE}


def test_openai_auth_error_is_502():
    _assert_502(
        openai.AuthenticationError(
            "bad key", response=httpx.Response(401, request=_REQ), body=None
        )
    )


def test_openai_connection_error_is_502():
    _assert_502(openai.APIConnectionError(request=_REQ))


def test_anthropic_timeout_is_502():
    _assert_502(anthropic.APITimeoutError(request=_REQ))


def test_unusable_claude_reply_is_502():
    _assert_502(AIResponseError("no text block"))


def test_other_errors_still_500():
    assert _client(RuntimeError("bug")).get("/boom").status_code == 500


def test_main_app_registers_the_handlers():
    src = (
        __import__("pathlib").Path(__file__).parents[1] / "app" / "main.py"
    ).read_text()
    assert "register_ai_error_handlers(app)" in src
