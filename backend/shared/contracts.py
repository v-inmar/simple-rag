"""Wire contracts only. Database and model responses stay inside their owners."""
from datetime import datetime
from typing import Literal, Self
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, PositiveInt, model_validator


class Contract(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Document(Contract):
    id: UUID
    filename: str
    format: Literal["txt", "md", "pdf", "docx"]
    status: Literal["ready"]
    created_at: datetime
    indexed_at: datetime
    chunk_count: PositiveInt


class Documents(Contract):
    documents: list[Document]


class Question(BaseModel):
    question: str = Field(strict=True, min_length=1, max_length=2000)


class Source(Contract):
    document_id: UUID
    filename: str
    page: PositiveInt | None


class Passage(Source):
    content: str = Field(min_length=1)


class Retrieval(Contract):
    passages: list[Passage] = Field(max_length=6)


class Citation(Source):
    number: PositiveInt
    excerpt: str


class Answer(Contract):
    status: Literal["answered", "insufficient_evidence"]
    answer: str = Field(min_length=1)
    citations: list[Citation] = Field(max_length=6)

    @model_validator(mode="after")
    def check_sources(self) -> Self:
        if bool(self.citations) != (self.status == "answered"):
            raise ValueError("Inconsistent answer status")
        for index, citation in enumerate(self.citations, 1):
            if citation.number != index or f"[{index}]" not in self.answer:
                raise ValueError("Invalid citation numbering")
        return self
