from dataclasses import dataclass

from app.domain.library import Embed, check_capacity
from app.infrastructure.ingestion import extract
from app.repositories.library import LibraryRepository
from shared.contracts import Document, Passage, Retrieval


@dataclass
class Library:
    repository: LibraryRepository
    embed: Embed

    def check_capacity(self) -> None:
        check_capacity(self.repository.count())

    def index(self, name: str, fmt: str, data: bytes) -> Document:
        chunks = extract(data, fmt)
        vectors = self.embed([chunk["content"] for chunk in chunks])
        return self.repository.publish(name, fmt, chunks, vectors)

    def retrieve(self, question: str) -> Retrieval:
        if not self.repository.count():
            return Retrieval(passages=[])
        rows = self.repository.search(question, self.embed([question])[0])
        return Retrieval(passages=[
            Passage(document_id=row["document_id"], filename=row["filename"],
                    page=row["page"], content=row["content"])
            for row in rows
        ])
