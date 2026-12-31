from fastapi import Request

from app.infrastructure.backend import Backend


def get_backend(request: Request) -> Backend:
    state = request.app.state
    return Backend(state.client, *state.services)
