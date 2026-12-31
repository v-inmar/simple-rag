from fastapi import APIRouter, Depends, Request

from app.api.dependencies import get_answers
from app.services.answers import Answers
from shared.contracts import Answer
from shared.web import read_question

router = APIRouter()


@router.post("/ask")
async def ask(request: Request, answers: Answers = Depends(get_answers)) -> Answer:
    return await answers.ask(await read_question(request))
