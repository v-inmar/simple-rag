FROM node:24-slim@sha256:57701ab7c5e907b8a28c043c4ae5dad66156fc2016bc05602f07d688cf2c0202 AS frontend
WORKDIR /ui
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/index.html frontend/tsconfig.json frontend/vite.config.js ./
COPY frontend/src ./src
RUN npm run check && npm run build
USER node
CMD ["node", "node_modules/vite/bin/vite.js", "preview", "--host", "0.0.0.0", "--port", "8000", "--strictPort", "--configLoader", "native"]

FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76 AS backend
WORKDIR /srv
ENV PYTHONDONTWRITEBYTECODE=1 TIKTOKEN_CACHE_DIR=/srv/tokenizer
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && pip check
RUN python -c "import tiktoken; tiktoken.get_encoding('cl100k_base')"
COPY backend/app ./app
USER 10001:10001
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log", "--no-proxy-headers"]

FROM backend AS test
USER root
COPY backend/test.txt .
RUN pip install --no-cache-dir -r test.txt
COPY backend/tests ./tests
USER 10001:10001
