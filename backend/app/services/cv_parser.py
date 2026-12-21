import fitz
from docx import Document
from io import BytesIO
from anthropic import Anthropic

from app.services.claude import CLAUDE_MODEL, NO_THINKING, first_text
import os

CV_MAX_CHARS = 15000
CV_SUMMARY_MAX_TOKENS = 500

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def extract_text_from_pdf(file_bytes: bytes) -> str:
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text


def extract_text_from_docx(file_bytes: bytes) -> str:
    doc = Document(BytesIO(file_bytes))
    return "\n".join([para.text for para in doc.paragraphs])


def extract_text(file_bytes: bytes, filename: str) -> str:
    filename_lower = filename.lower()
    if filename_lower.endswith(".pdf"):
        return extract_text_from_pdf(file_bytes)
    elif filename_lower.endswith(".docx"):
        return extract_text_from_docx(file_bytes)
    else:
        raise ValueError(f"Unsupported file type: {filename}")


def summarize_research_interests(cv_text: str) -> str:
    if len(cv_text) > CV_MAX_CHARS:
        cv_text = cv_text[:CV_MAX_CHARS]

    response = client.messages.create(
        model=CLAUDE_MODEL,
        thinking=NO_THINKING,
        max_tokens=CV_SUMMARY_MAX_TOKENS,
        messages=[
            {
                "role": "user",
                "content": f"""Analyze this CV/resume and extract the person's research interests,
technical skills, and academic focus areas. Summarize in 2-3 concise paragraphs
that would help match them with potential research advisors.

Focus on:
- Research topics and methodologies
- Technical domains and tools
- Academic interests and thesis/project themes

CV Text:
{cv_text}

Research Interest Summary:"""
            }
        ]
    )
    return first_text(response)
