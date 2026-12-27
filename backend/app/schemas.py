from pydantic import BaseModel, Field, field_validator

from app.services.institutions import display_affiliation
from datetime import datetime
from typing import Annotated, Optional, List

# Input caps: every text field here is sent to a paid AI API, so unbounded input = unbounded cost.
UniversityName = Annotated[str, Field(min_length=1, max_length=100)]


class PaperResponse(BaseModel):
    id: int
    title: str
    year: Optional[int]
    venue: Optional[str]
    citation_count: Optional[int]

    class Config:
        from_attributes = True


class FacultyResponse(BaseModel):
    id: int
    name: str
    affiliation: Optional[str]
    h_index: Optional[int]
    paper_count: Optional[int]
    semantic_scholar_id: Optional[str]
    research_tags: list[str] = []
    # from the OpenAlex/ORCID check; all None until a row has been checked
    homepage: Optional[str] = None
    openalex_id: Optional[str] = None
    orcid: Optional[str] = None
    status: Optional[str] = None  # active / unconfirmed / moved / unresolved
    status_source: Optional[str] = None  # orcid / papers / openalex
    status_note: Optional[str] = None
    checked_at: Optional[datetime] = None

    @field_validator("affiliation")
    @classmethod
    def _readable_affiliation(cls, v: Optional[str]) -> Optional[str]:
        # stored labels are list keys like "Johns_Hopkins_Biostatistics"
        return display_affiliation(v)

    class Config:
        from_attributes = True


class SearchResult(BaseModel):
    faculty: FacultyResponse
    similarity: float
    papers: list[PaperResponse] = []


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=1000)
    limit: int = Field(default=10, ge=1, le=50)
    min_h_index: int = Field(default=0, ge=0, le=1000)
    universities: Optional[List[UniversityName]] = Field(default=None, max_length=60)
    show_all: bool = False  # include professors who moved to another school


class ExplanationRequest(BaseModel):
    interests: str = Field(min_length=1, max_length=4000)
    faculty_id: int


class BreakdownItem(BaseModel):
    level: str
    reason: str


class ExplanationBreakdown(BaseModel):
    topic_alignment: Optional[BreakdownItem] = None
    paper_relevance: Optional[BreakdownItem] = None
    research_fit: Optional[BreakdownItem] = None


class ExplanationResponse(BaseModel):
    explanation: str
    breakdown: Optional[ExplanationBreakdown] = None


class CVUploadResponse(BaseModel):
    extracted_interests: str
    results: list[SearchResult]


class ExplorePaper(BaseModel):
    id: int
    title: str
    abstract: Optional[str]
    year: Optional[int]
    venue: Optional[str]
    faculty_name: Optional[str] = None

    class Config:
        from_attributes = True


class ExploreStartRequest(BaseModel):
    initial_interest: str = Field(min_length=3, max_length=500)


class ExploreStartResponse(BaseModel):
    session_id: str
    papers: list[ExplorePaper]
    prompt: str


class ExploreRespondRequest(BaseModel):
    session_id: str = Field(
        pattern=r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"
    )
    response: str = Field(min_length=1, max_length=2000)


class ExploreRespondResponse(BaseModel):
    papers: list[ExplorePaper]
    prompt: str
    is_ready: bool


class ExploreFinishRequest(BaseModel):
    session_id: str = Field(
        pattern=r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"
    )


class FacultyMatch(BaseModel):
    faculty: FacultyResponse
    similarity: float
    explanation: str
    key_paper: Optional[str] = None


class ExploreFinishResponse(BaseModel):
    direction_summary: str
    direction_description: str
    faculty_matches: list[FacultyMatch]
