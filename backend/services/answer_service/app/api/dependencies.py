from fastapi import Depends, Request

from app.infrastructure.generation import generate
from app.services.answers import Answers, Generate


def get_generator() -> Generate:
    return generate


def get_answers(request: Request, generator: Generate = Depends(get_generator)) -> Answers:
    return Answers(request.app.state.client, generator)
