import logging

from fastapi import APIRouter, UploadFile, File, HTTPException, Query, Depends, Request
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app.schemas import CVUploadResponse
from app.services.cv_parser import extract_text, summarize_research_interests
from app.services.embeddings import get_embedding
from app.services.search import search_faculty_by_embedding

from app.limiter import limiter, ai_cap

logger = logging.getLogger(__name__)
router = APIRouter()

MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post("/cv", response_model=CVUploadResponse)
@ai_cap
@limiter.limit("10/minute")
# plain def: the Claude, OpenAI and DB calls below block, so FastAPI must run this
# in its threadpool instead of on the event loop
def upload_cv(
    request: Request,
    file: UploadFile = File(...),
    limit: int = Query(default=10, ge=1, le=20),
    min_h_index: Optional[int] = Query(default=0, ge=0),
    universities: Optional[list[str]] = Query(default=None),
    show_all: bool = Query(default=False),
    db: Session = Depends(get_db),
):
    if universities and (
        len(universities) > 60 or any(len(u) > 100 for u in universities)
    ):
        raise HTTPException(
            status_code=400, detail="Too many or too long university filters"
        )

    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")

    filename_lower = file.filename.lower()
    if not (filename_lower.endswith(".pdf") or filename_lower.endswith(".docx")):
        raise HTTPException(
            status_code=400, detail="Only PDF and DOCX files are supported"
        )

    try:
        # read at most one byte past the limit, enough to tell the file is too big
        file_bytes = file.file.read(MAX_FILE_SIZE + 1)
    except Exception as e:
        logger.warning("CV read failed: %s", e)
        raise HTTPException(status_code=400, detail="Could not read the uploaded file")

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail=f"File is larger than the {MAX_FILE_SIZE // (1024 * 1024)}MB limit. "
            "Please upload a smaller file.",
        )

    try:
        cv_text = extract_text(file_bytes, file.filename)
    except Exception as e:
        logger.warning("CV parse failed: %s", e)
        raise HTTPException(
            status_code=400, detail="Could not parse the file. Try another PDF or DOCX."
        )

    if not cv_text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from file")

    try:
        interests_summary = summarize_research_interests(cv_text)
    except Exception:
        logger.exception("CV analysis failed")
        raise HTTPException(
            status_code=502,
            detail="CV analysis is unavailable right now. Please try again later.",
        )

    try:
        query_embedding = get_embedding(interests_summary)
    except Exception:
        logger.exception("Embedding failed")
        raise HTTPException(
            status_code=502,
            detail="Search is unavailable right now. Please try again later.",
        )

    search_results = search_faculty_by_embedding(
        db=db,
        embedding=query_embedding,
        limit=limit,
        min_h_index=min_h_index,
        universities=universities,
        show_all=show_all,
    )

    return CVUploadResponse(
        extracted_interests=interests_summary, results=search_results
    )
