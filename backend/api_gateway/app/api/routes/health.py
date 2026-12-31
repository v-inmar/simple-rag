import asyncio

import httpx
from fastapi import APIRouter, Request, Response

from shared.health import Health

router = APIRouter()


async def probe(client: httpx.AsyncClient, service: str) -> Health:
    try:
        result = await client.get(f"{service}/health")
        if result.status_code in (200, 503):
            status = Health.model_validate_json(result.content)
            if status.ready == (result.status_code == 200):
                return status
    except (httpx.HTTPError, ValueError):
        pass
    return Health(ready=False, configured=False)


@router.get("/api/health")
async def health(request: Request, response: Response) -> Health:
    state = request.app.state
    statuses = await asyncio.gather(*(probe(state.client, url) for url in state.services))
    ready = all(status.ready for status in statuses)
    if not ready:
        response.status_code = 503
    return Health(ready=ready, configured=all(status.configured for status in statuses))
