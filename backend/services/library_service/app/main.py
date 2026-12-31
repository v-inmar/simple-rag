from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from threading import Lock

from fastapi import FastAPI
from sqlalchemy.exc import SQLAlchemyError

from app.api.routes import documents
from app.api.routes.health import router
from app.infrastructure.database.engine import create_database
from shared.errors import Problem
from shared.web import install_middleware


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.engine = create_database()
    try:
        yield
    finally:
        app.state.engine.dispose()


def create_app() -> FastAPI:
    app = FastAPI(lifespan=lifespan, openapi_url=None)
    app.state.slot = Lock()
    install_middleware(app)

    @app.exception_handler(SQLAlchemyError)
    async def unavailable(request, exc):
        raise Problem(503, "database_unavailable", "Database unavailable. Retry shortly.")

    app.include_router(router)
    app.include_router(documents.router)
    return app


app = create_app()
