"""Request and response formats for POST /ask (the exact format in the task PDF)."""
from typing import Literal

from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., description="The question about the book.")


class Source(BaseModel):
    section: str
    page: int = Field(..., ge=1, le=48, description="PDF page, 1 to 48")
    type: Literal["text", "table", "figure", "formula"]
    label: str = ""


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]
