import re
from typing import Annotated

from fastapi import APIRouter, Depends, Request
from starlette.concurrency import run_in_threadpool
from starlette.datastructures import UploadFile
from starlette.formparsers import MultiPartParser

from app.api.dependencies import get_library
from app.services.library import Library
from shared.contracts import Document, Documents, Retrieval
from shared.errors import Problem
from shared.web import bounded, document_id, read_question

router = APIRouter()
LibraryDep = Annotated[Library, Depends(get_library)]


@router.get("/documents")
def documents(library: LibraryDep) -> Documents:
    return Documents(documents=library.repository.documents())


@router.delete("/documents/{doc_id}", status_code=204)
def delete(doc_id: str, library: LibraryDep):
    library.repository.delete(document_id(doc_id))


async def read_upload(request: Request) -> tuple[str, str, bytes]:
    body = bytearray()
    async for part in bounded(request):
        body.extend(part)

    async def stream():
        yield bytes(body)

    malformed = Problem(400, "malformed_request", "Select one file.")
    try:
        form = await MultiPartParser(request.headers, stream(), max_files=1, max_fields=0).parse()
    except Exception:
        raise malformed from None
    try:
        file = form.get("file")
        if not isinstance(file, UploadFile) or not file.filename:
            raise malformed
        name = re.split(r"[/\\]", file.filename)[-1].strip()
        if not name.isprintable() or len(name) > 255:
            raise malformed
        fmt = name.rpartition(".")[2].lower()
        if "." not in name or fmt not in {"pdf", "docx", "txt", "md"}:
            raise Problem(415, "unsupported_format", "Choose a PDF, DOCX, TXT or MD file.")
        if file.size > 10_000_000:
            raise Problem(413, "upload_too_large", "Choose a file up to 10 MB.")
        data = await file.read()
    finally:
        await form.close()
    return name, fmt, data


@router.post("/documents", status_code=201)
async def upload(request: Request, library: LibraryDep) -> Document:
    slot = request.app.state.slot
    if not slot.acquire(blocking=False):
        raise Problem(409, "ingestion_busy", "Another upload is in progress. Please retry.")
    try:
        await run_in_threadpool(library.check_capacity)
        name, fmt, data = await read_upload(request)
        return await run_in_threadpool(library.index, name, fmt, data)
    finally:
        slot.release()


@router.post("/retrieve")
async def retrieve(request: Request, library: LibraryDep) -> Retrieval:
    question = await read_question(request)
    return await run_in_threadpool(library.retrieve, question.question)
