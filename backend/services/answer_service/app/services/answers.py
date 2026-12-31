from collections.abc import Callable
from dataclasses import dataclass

import httpx
from starlette.concurrency import run_in_threadpool

from app.domain.citations import cite, unsupported
from app.infrastructure.library import retrieve
from app.schemas.evidence import Evidence
from shared.contracts import Answer, Passage, Question

Generate = Callable[[str, list[Passage]], Evidence]


@dataclass
class Answers:
    library: httpx.AsyncClient
    generate: Generate

    async def ask(self, question: Question) -> Answer:
        hits = await retrieve(self.library, question)
        if not hits.passages:
            return unsupported()
        evidence = await run_in_threadpool(self.generate, question.question, hits.passages)
        return cite(evidence, hits.passages)
