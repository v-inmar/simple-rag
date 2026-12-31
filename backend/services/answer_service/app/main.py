import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI

from app.api.routes import ask, health
from shared.web import install_middleware


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    async with httpx.AsyncClient(
        base_url=os.getenv("LIBRARY_URL", "http://library:8000"),
        timeout=httpx.Timeout(70, connect=3), trust_env=False,
    ) as client:
        app.state.client = client
        yield


def create_app() -> FastAPI:
    app = FastAPI(lifespan=lifespan, openapi_url=None)
    install_middleware(app)
    app.include_router(health.router)
    app.include_router(ask.router)
    return app


app = create_app()
