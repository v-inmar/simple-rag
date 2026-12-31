import os
from contextlib import contextmanager

from openai import OpenAI, APIError, APITimeoutError
from pydantic import ValidationError

from shared.errors import Problem, invalid_provider_response


@contextmanager
def client():
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        raise Problem(503, "provider_not_configured", "Set OPENAI_API_KEY in .env and recreate the backend.")
    try:
        with OpenAI(api_key=key, timeout=60, max_retries=0) as api:
            yield api
    except APITimeoutError:
        raise Problem(504, "provider_timeout", "OpenAI timed out. Please retry.") from None
    except APIError:
        raise Problem(503, "provider_unavailable", "OpenAI request failed. Check your key, quota and connection.") from None
    except (ValidationError, TypeError, AttributeError, ValueError):
        raise invalid_provider_response() from None
