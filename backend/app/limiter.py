"""One rate limiter for the whole app.

Before Dec 2026 each router built its own Limiter, which slowapi never consulted,
so no per-route limit was enforced (verified live: 22 calls to a 20/minute route all passed).
"""
import os

from slowapi import Limiter


def client_ip(request) -> str:
    """Real client IP behind Railway's proxy.

    Prefer X-Real-IP set by the proxy, else the right-most X-Forwarded-For entry
    (the one the proxy appended; earlier entries can be forged by the client).
    """
    real = request.headers.get("x-real-ip")
    if real:
        return real.strip()
    xff = request.headers.get("x-forwarded-for")
    if xff:
        return xff.split(",")[-1].strip()
    return request.client.host if request.client else "unknown"


def _everyone(request) -> str:
    return "all-users"


limiter = Limiter(key_func=client_ip, default_limits=["100/minute"])

# Hard ceiling on paid AI calls across ALL users, so a scripted attack can't run up the bill.
AI_DAILY_CAP = os.environ.get("AI_DAILY_CAP", "1500/day")
ai_cap = limiter.shared_limit(AI_DAILY_CAP, scope="ai-global", key_func=_everyone)
