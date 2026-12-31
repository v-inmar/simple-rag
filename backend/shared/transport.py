"""HTTP boundaries for fixed internal destinations."""
from typing import TypeVar

import httpx
from pydantic import BaseModel, ValidationError

from shared.errors import Problem
from shared.web import internal_error

T = TypeVar("T", bound=BaseModel)

# Never relay arbitrary downstream text, even when it resembles a known error.
ERRORS = {
    "malformed_request": (400, "Invalid request. Please retry."),
    "document_not_found": (404, "This document no longer exists."),
    "library_full": (409, "Remove a document to free up space."),
    "ingestion_busy": (409, "Another upload is in progress. Please retry."),
    "upload_too_large": (413, "Choose a file up to 10 MB."),
    "extraction_limit": (413, "This document is too complex. Split it into smaller files."),
    "unsupported_format": (415, "Choose a PDF, DOCX, TXT or MD file."),
    "invalid_document": (422, "Check the format, password protection or UTF-8 encoding."),
    "no_text": (422, "Choose a file with readable text. Scans require OCR."),
    "invalid_question": (422, "Enter a question of up to 2,000 characters."),
    "invalid_id": (422, "Invalid document ID."),
    "invalid_provider_response": (502, "The model returned an invalid result. Please retry."),
    "database_unavailable": (503, "Database unavailable. Retry shortly."),
    "provider_not_configured": (503, "Set OPENAI_API_KEY in .env and recreate the backend."),
    "provider_unavailable": (503, "OpenAI request failed. Check your key, quota and connection."),
    "provider_timeout": (504, "OpenAI timed out. Please retry."),
}


async def send(client: httpx.AsyncClient, method: str, url: str, expected: int = 200,
               **kwargs) -> httpx.Response:
    try:
        response = await client.request(method, url, **kwargs)
    except httpx.HTTPError:
        raise internal_error() from None
    if response.status_code == expected:
        return response
    try:
        code = response.json()["error"]["code"]
        status, message = ERRORS[code]
    except (ValueError, KeyError, TypeError, RecursionError):
        raise internal_error() from None
    if status != response.status_code:
        raise internal_error()
    raise Problem(status, code, message)


def decode(response: httpx.Response, schema: type[T]) -> T:
    try:
        return schema.model_validate_json(response.content)
    except ValidationError:
        raise internal_error() from None
