from dataclasses import dataclass
from uuid import UUID

import httpx
from fastapi import Request

from shared.contracts import Answer, Document, Documents, Question
from shared.transport import decode, send
from shared.web import bounded


@dataclass
class Backend:
    client: httpx.AsyncClient
    library: str
    answer: str

    async def documents(self) -> Documents:
        return decode(await send(self.client, "GET", f"{self.library}/documents"), Documents)

    async def delete(self, doc_id: UUID) -> None:
        await send(self.client, "DELETE", f"{self.library}/documents/{doc_id}", 204)

    async def upload(self, request: Request) -> Document:
        # The parser allows 4096 chunks (64 sequential embedding batches).
        response = await send(
            self.client, "POST", f"{self.library}/documents", 201,
            headers={"content-type": request.headers.get("content-type", "")},
            content=bounded(request), timeout=httpx.Timeout(4200, connect=3, write=60),
        )
        return decode(response, Document)

    async def ask(self, question: Question) -> Answer:
        response = await send(self.client, "POST", f"{self.answer}/ask",
                              json=question.model_dump(), timeout=httpx.Timeout(150, connect=3))
        return decode(response, Answer)
