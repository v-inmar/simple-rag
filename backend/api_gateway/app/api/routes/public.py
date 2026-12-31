from typing import Annotated

from fastapi import APIRouter, Depends, Request

from app.api.dependencies import get_backend
from app.infrastructure.backend import Backend
from shared.contracts import Answer, Document, Documents
from shared.web import document_id, read_question

router = APIRouter(prefix="/api")
BackendDep = Annotated[Backend, Depends(get_backend)]


@router.get("/documents")
async def documents(backend: BackendDep) -> Documents:
    return await backend.documents()


@router.post("/documents", status_code=201)
async def upload(request: Request, backend: BackendDep) -> Document:
    return await backend.upload(request)


@router.delete("/documents/{doc_id}", status_code=204)
async def delete(doc_id: str, backend: BackendDep):
    await backend.delete(document_id(doc_id))


@router.post("/ask")
async def ask(request: Request, backend: BackendDep) -> Answer:
    return await backend.ask(await read_question(request))
