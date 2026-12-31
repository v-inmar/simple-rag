from types import SimpleNamespace as Record
from unittest.mock import MagicMock

import pytest

from app.infrastructure import embeddings
from shared import openai_client as provider
from shared.errors import Problem


@pytest.fixture
def sdk(monkeypatch):
    fake = MagicMock()
    monkeypatch.setenv("OPENAI_API_KEY","test")
    monkeypatch.setattr(provider, "OpenAI", fake)
    return fake.return_value.__enter__.return_value


def test_batches(sdk):
    batch = [Record(index=i,embedding=[float(i+1)]*1536) for i in range(64)]
    sdk.embeddings.create.side_effect = [Record(data=batch[::-1]),Record(data=batch[:1])]
    result = embeddings.embed(["test"]*65)
    assert len(result)==65 and result[0][0]==1
    assert [len(c.kwargs["input"]) for c in sdk.embeddings.create.call_args_list] == [64,1]


def test_incomplete_embeddings(sdk):
    sdk.embeddings.create.return_value = Record(data=[])
    with pytest.raises(Problem,match="invalid_provider_response"):
        embeddings.embed(["test"])


def test_late_timeout(sdk):
    sdk.embeddings.create.side_effect = [
        Record(data=[Record(index=i,embedding=[1]*1536) for i in range(64)]),
        provider.APITimeoutError(request=MagicMock())]
    with pytest.raises(Problem,match="provider_timeout"):
        embeddings.embed(["test"]*65)


def test_missing_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY",raising=False)
    with pytest.raises(Problem,match="provider_not_configured"):
        embeddings.embed(["test"])


def test_rate_limit(sdk):
    sdk.embeddings.create.side_effect = provider.APIError("throttled", request=MagicMock(), body=None)
    with pytest.raises(Problem, match="provider_unavailable"):
        embeddings.embed(["test"])
