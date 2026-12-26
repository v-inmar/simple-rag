import json
import os
import re
from threading import Lock
from uuid import UUID

import psycopg
import tiktoken
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from starlette.concurrency import run_in_threadpool
from starlette.datastructures import UploadFile
from starlette.formparsers import MultiPartParser
from starlette.middleware.trustedhost import TrustedHostMiddleware

from . import provider, storage
from .errors import Problem
from .ingestion import extract

ORIGIN = os.getenv("APP_ORIGIN", "http://127.0.0.1:8000")
slot = Lock()

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])


def check_database():
    with psycopg.connect(connect_timeout=3) as connection:
        row = connection.execute(
            "SELECT extversion FROM pg_extension WHERE extname = 'vector' AND to_regclass('chunks') IS NOT NULL"
        ).fetchone()
        return bool(row)


@app.get("/api/health")
def health(response: Response):
    response.headers["Cache-Control"] = "no-store"
    try:
        ready = check_database() and bool(tiktoken.get_encoding("cl100k_base"))
    except (psycopg.Error, OSError, ValueError):
        ready = False
    if not ready:
        response.status_code = 503
    return {"ready": ready, "configured": bool(os.getenv("OPENAI_API_KEY", "").strip())}


@app.middleware("http")
async def protect(request: Request, call_next):
    try:
        if request.method in {"POST", "DELETE"} and request.headers.get("origin") != ORIGIN:
            raise Problem(403, "origin_denied", "Open the library at " + ORIGIN)
        response = await call_next(request)
    except Problem as exc:
        response = error(exc)
    except psycopg.Error:
        response = error(Problem(503, "database_unavailable", "Database unavailable. Retry shortly."))
    except Exception:
        response = error(Problem(500, "internal_error", "Request failed. Please retry."))
    response.headers["Cache-Control"] = "no-store"
    return response


def error(exc):
    return JSONResponse({"error": {"code": exc.code, "message": exc.message}}, exc.status)


async def bounded(request, limit):
    body = bytearray()
    async for part in request.stream():
        if len(body) + len(part) > limit:
            raise Problem(413, "upload_too_large", "Request too large. Files must be at most 10 MB.")
        body.extend(part)
    return bytes(body)


@app.get("/api/documents")
def documents():
    return {"documents": storage.documents()}


@app.delete("/api/documents/{doc_id}", status_code=204)
def delete(doc_id: str):
    try:
        storage.delete(UUID(doc_id))
    except ValueError:
        raise Problem(422, "invalid_id", "Invalid document ID.")


def index(name, fmt, data):
    chunks = extract(data, fmt)
    vectors = provider.embed([c["content"] for c in chunks])
    return storage.publish(name, fmt, chunks, vectors)


@app.post("/api/documents", status_code=201)
async def upload(request: Request):
    if not slot.acquire(blocking=False):
        raise Problem(409, "ingestion_busy", "Another upload is in progress. Please retry.")
    try:
        storage.check_capacity(await run_in_threadpool(storage.count))
        body = await bounded(request, 10_065_536)

        async def stream():
            yield body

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
        del body
        return await run_in_threadpool(index, name, fmt, data)
    finally:
        slot.release()


def query(question):
    if not storage.count():
        return provider.EMPTY
    hits = storage.search(question, provider.embed([question])[0])
    return provider.answer(question, hits)


@app.post("/api/ask")
async def ask(request: Request):
    try:
        payload = json.loads(await bounded(request, 32768))
        question = payload.get("question") if isinstance(payload, dict) else None
    except (ValueError, RecursionError):
        raise Problem(400, "malformed_request", "Send a JSON question.") from None
    if not isinstance(question, str) or not question.strip() or len(question) > 2000 or "\0" in question:
        raise Problem(422, "invalid_question", "Enter a question of up to 2,000 characters.")
    return await run_in_threadpool(query, question.strip())
