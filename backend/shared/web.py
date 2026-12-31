"""Bounded request parsing and safe HTTP errors for the local services."""
import json
import logging
from collections.abc import AsyncIterator
from time import monotonic
from uuid import UUID

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from shared.contracts import Question
from shared.errors import Problem

UPLOAD_LIMIT = 10_065_536
logger = logging.getLogger("uvicorn.error")


async def bounded(request: Request, limit: int = UPLOAD_LIMIT) -> AsyncIterator[bytes]:
    size = 0
    async for part in request.stream():
        size += len(part)
        if size > limit:
            raise Problem(413, "upload_too_large", "Request too large. Files must be at most 10 MB.")
        yield part


async def read_question(request: Request) -> Question:
    body = bytearray()
    async for part in bounded(request, 32768):
        body.extend(part)
    try:
        payload = json.loads(body)
    except (ValueError, RecursionError):
        raise Problem(400, "malformed_request", "Send a JSON question.") from None
    try:
        value = Question.model_validate(payload).question.strip()
        if value and "\0" not in value:
            return Question(question=value)
    except ValidationError:
        pass
    raise Problem(422, "invalid_question", "Enter a question of up to 2,000 characters.")


def document_id(doc_id: str) -> UUID:
    try:
        return UUID(doc_id)
    except ValueError:
        raise Problem(422, "invalid_id", "Invalid document ID.") from None


def internal_error() -> Problem:
    return Problem(500, "internal_error", "Request failed. Please retry.")


def install_middleware(app: FastAPI, origin: str | None = None) -> None:
    @app.middleware("http")
    async def protect(request: Request, call_next):
        start = monotonic()
        error = None
        try:
            if origin and request.method in {"POST", "DELETE"} and request.headers.get("origin") != origin:
                raise Problem(403, "origin_denied", "Open the library at " + origin)
            response = await call_next(request)
        except Problem as exc:
            error = exc
        except Exception:
            error = internal_error()
        if error:
            response = JSONResponse({"error": {"code": error.code, "message": error.message}}, error.status)
        response.headers["Cache-Control"] = "no-store"
        logger.info(json.dumps({
            "operation": getattr(request.scope.get("route"), "name", "request"),
            "duration_ms": round((monotonic() - start) * 1000),
            "error": error.code if error else None,
        }))
        return response
