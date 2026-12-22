from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import ARRAY
from pgvector.sqlalchemy import Vector

from app.database import Base


class Faculty(Base):
    __tablename__ = "faculty"

    id = Column(Integer, primary_key=True, index=True)

    semantic_scholar_id = Column(String(50), unique=True, index=True)

    name = Column(String(255), nullable=False)
    affiliation = Column(String(500), index=True)
    homepage = Column(String(500))

    h_index = Column(Integer)
    citation_count = Column(Integer)
    paper_count = Column(Integer)

    research_sumary = Column(Text)
    research_tags = Column(ARRAY(String), nullable=True)

    embedding = Column(Vector(1536))

    created_at = Column(DateTime, server_default=func.now())

    # Filled by scripts/refresh_faculty.py (OpenAlex + ORCID). Added Dec 2026 by
    # scripts/add_refresh_columns.py: run that BEFORE deploying this model.
    openalex_id = Column(String(20), unique=True, index=True)
    orcid = Column(String(40))
    status = Column(String(20))  # active / unconfirmed / moved / unresolved
    status_source = Column(String(20))  # orcid / papers / openalex
    status_note = Column(String(255))  # e.g. where ORCID says they work now
    checked_at = Column(DateTime)

    papers = relationship("Paper", back_populates="faculty")


class Paper(Base):
    __tablename__ = "papers"

    id = Column(Integer, primary_key=True, index=True)

    faculty_id = Column(Integer, ForeignKey("faculty.id"), index=True)

    title = Column(Text, nullable=False)
    abstract = Column(Text)
    year = Column(Integer)
    venue = Column(String(500))
    citation_count = Column(Integer)

    embedding = Column(Vector(1536), nullable=True)

    faculty = relationship("Faculty", back_populates="papers")
