import os

from fastapi import APIRouter

from shared.health import Health

router = APIRouter()


@router.get("/health")
def health() -> Health:
    return Health(ready=True, configured=bool(os.getenv("OPENAI_API_KEY", "").strip()))
