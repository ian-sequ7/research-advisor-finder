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

    Verified on prod (Dec 2026): Railway's edge overwrites client-sent X-Real-IP and
    X-Forwarded-For (30 spoofed requests were still limited by the real IP). Without a
    proxy in front (bare docker-compose), these headers are client-controlled.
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
# Per-visitor share of that budget, so one IP can't lock everyone else out for the day.
AI_DAILY_CAP_PER_IP = os.environ.get("AI_DAILY_CAP_PER_IP", "200/day")


def ai_cap(func=None, *, cost: int = 1):
    """Both daily caps, as @ai_cap or @ai_cap(cost=n) for routes that make n AI calls.

    slowapi checks limits in the order they were registered (bottom decorator first) and
    counts each one before checking the next. So put @ai_cap ABOVE the route's
    @limiter.limit: a request blocked per minute then never spends the daily budgets, and
    the per-IP cap (registered before the global one) keeps a blocked IP off the global count.
    """

    def decorate(f):
        per_ip = limiter.shared_limit(
            AI_DAILY_CAP_PER_IP, scope="ai-per-ip", key_func=client_ip, cost=cost
        )
        everyone = limiter.shared_limit(
            AI_DAILY_CAP, scope="ai-global", key_func=_everyone, cost=cost
        )
        return everyone(per_ip(f))

    return decorate(func) if func else decorate
