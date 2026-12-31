import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI
from starlette.middleware.trustedhost import TrustedHostMiddleware

from app.api.routes.health import router
from app.api.routes import public
from shared.web import install_middleware


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    async with httpx.AsyncClient(trust_env=False, timeout=4) as client:
        app.state.client = client
        yield


def create_app() -> FastAPI:
    app = FastAPI(lifespan=lifespan, openapi_url=None)
    app.state.services = (
        os.getenv("LIBRARY_URL", "http://library:8000"),
        os.getenv("ANSWER_URL", "http://answer:8000"),
    )
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])
    app.include_router(router)
    app.include_router(public.router)
    install_middleware(app, os.getenv("APP_ORIGIN") or "http://127.0.0.1:8000")
    return app


app = create_app()
