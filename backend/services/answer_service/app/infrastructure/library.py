import httpx

from shared.contracts import Question, Retrieval
from shared.transport import decode, send


async def retrieve(client: httpx.AsyncClient, question: Question) -> Retrieval:
    response = await send(client, "POST", "/retrieve", json=question.model_dump())
    return decode(response, Retrieval)
