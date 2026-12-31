import os

import tiktoken
from fastapi import APIRouter, Request, Response
from sqlalchemy.exc import SQLAlchemyError

from app.repositories.library import is_ready
from shared.health import Health

router = APIRouter()


@router.get("/health")
def health(request: Request, response: Response) -> Health:
    try:
        ready = is_ready(request.app.state.engine) and bool(tiktoken.get_encoding("cl100k_base"))
    except (SQLAlchemyError, OSError, ValueError):
        ready = False
    if not ready:
        response.status_code = 503
    return Health(ready=ready, configured=bool(os.getenv("OPENAI_API_KEY", "").strip()))
