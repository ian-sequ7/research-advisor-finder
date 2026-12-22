import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded

from app.database import engine, Base
from app import models  # noqa: F401  registers tables on Base before create_all
from app.routers import search, upload, explore
from app.limiter import limiter
from app.errors import register_ai_error_handlers

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Research Advisor Finder API",
    description="Find faculty with similar research interests",
    version="1.0.0",
    # API docs are public by default; only expose them when ENABLE_DOCS=1 (e.g. locally).
    docs_url="/docs" if os.environ.get("ENABLE_DOCS") == "1" else None,
    redoc_url=None,
    openapi_url="/openapi.json" if os.environ.get("ENABLE_DOCS") == "1" else None,
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
register_ai_error_handlers(app)
app.add_middleware(SlowAPIMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://localhost:3000",
        "https://research-advisor-finder.vercel.app",
        os.environ.get("FRONTEND_URL", "http://localhost:3000"),
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(search.router, prefix="/api/search", tags=["search"])
app.include_router(upload.router, prefix="/api/upload", tags=["upload"])
app.include_router(explore.router, prefix="/api/explore", tags=["explore"])


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/")
def root():
    return {
        "message": "Research Advisor Finder API",
        "docs": "/docs",
        "health": "/health",
    }
