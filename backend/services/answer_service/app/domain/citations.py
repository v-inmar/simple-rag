import re

from app.schemas.evidence import Evidence
from shared.contracts import Answer, Citation, Passage
from shared.errors import invalid_provider_response


def unsupported() -> Answer:
    return Answer(status="insufficient_evidence",
                  answer="The documents do not provide enough evidence.", citations=[])


def cite(evidence: Evidence, passages: list[Passage]) -> Answer:
    text = evidence.answer.strip()
    if not text and not evidence.sources:
        return unsupported()
    if not text or not evidence.sources or re.search(r"\[\d+\]", text):
        raise invalid_provider_response()
    citations = []
    for number in dict.fromkeys(evidence.sources):
        if not 1 <= number <= len(passages):
            raise invalid_provider_response()
        row = passages[number - 1]
        citations.append(Citation(number=len(citations) + 1, document_id=row.document_id,
                                  filename=row.filename, page=row.page, excerpt=row.content))
    markers = " ".join(f"[{citation.number}]" for citation in citations)
    return Answer(status="answered", answer=f"{text} {markers}", citations=citations)
