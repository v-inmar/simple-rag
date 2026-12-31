from pydantic import BaseModel, ConfigDict


class Evidence(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    answer: str
    sources: list[int]
