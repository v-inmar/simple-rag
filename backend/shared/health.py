from pydantic import BaseModel, ConfigDict


class Health(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    ready: bool
    configured: bool
