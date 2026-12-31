from fastapi import Depends, Request

from app.domain.library import Embed
from app.infrastructure.embeddings import embed
from app.repositories.library import LibraryRepository
from app.services.library import Library


def get_embedder() -> Embed:
    return embed


def get_library(request: Request, embedder: Embed = Depends(get_embedder)) -> Library:
    return Library(LibraryRepository(request.app.state.engine), embedder)
