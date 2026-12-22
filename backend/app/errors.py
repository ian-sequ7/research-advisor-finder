"""Turn failures of the paid AI APIs (OpenAI embeddings, Claude) into a clean 502.

Without this, an expired key, timeout or outage surfaced as a bare 500 with a stack trace
in the logs and "Internal Server Error" for the user.
"""

import logging

import anthropic
import openai
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

logger = logging.getLogger(__name__)

AI_UNAVAILABLE = (
    "The AI service is unavailable right now. Please try again in a minute."
)

# Client timeouts in seconds; the OpenAI SDK default is 600.
OPENAI_TIMEOUT = 30
ANTHROPIC_TIMEOUT = 60


class AIResponseError(ValueError):
    """Claude answered, but not in the shape the code asked for."""


async def _ai_unavailable(request: Request, exc: Exception) -> JSONResponse:
    # type name only: SDK messages can echo parts of request headers
    logger.warning("upstream AI error on %s: %s", request.url.path, type(exc).__name__)
    return JSONResponse(status_code=502, content={"detail": AI_UNAVAILABLE})


# Routes that catch Exception must re-raise these so the 502 handler sees them.
UPSTREAM_ERRORS = (openai.OpenAIError, anthropic.AnthropicError, AIResponseError)


def register_ai_error_handlers(app: FastAPI) -> None:
    for exc in UPSTREAM_ERRORS:
        app.add_exception_handler(exc, _ai_unavailable)
