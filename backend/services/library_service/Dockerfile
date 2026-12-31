FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS runtime
WORKDIR /srv
ENV PYTHONDONTWRITEBYTECODE=1
COPY backend/services/library_service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && pip check
ENV TIKTOKEN_CACHE_DIR=/srv/tokenizer
RUN python -c "import tiktoken; tiktoken.get_encoding('cl100k_base')"
COPY backend/shared/contracts.py backend/shared/errors.py backend/shared/health.py backend/shared/openai_client.py backend/shared/web.py ./shared/
COPY backend/services/library_service/app ./app
USER 10001:10001
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log", "--no-proxy-headers"]

FROM runtime AS test
USER root
COPY backend/infrastructure/test.txt .
RUN pip install --no-cache-dir -r test.txt && pip check
COPY backend/services/library_service/tests ./tests
USER 10001:10001
