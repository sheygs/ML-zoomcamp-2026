# Base image required by the assignment (Question 5). The tag is frozen, so its
# Debian packages are never patched; Scout's CVE warning is expected here.
FROM python:3.11.15-slim-bookworm@sha256:d29f48a31a8b408ed19272ca1e7b10ebae13b240a27e862d3d4217c528e2e0c3

COPY --from=ghcr.io/astral-sh/uv:0.10.11@sha256:3472e43b4e738cf911c99d41bb34331280efad54c73b1def654a6227bb59b2b4 /uv /uvx /bin/

ENV PATH="/code/.venv/bin:$PATH" \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /code
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev

COPY artifacts/ ./artifacts/
COPY lead_scoring/ ./lead_scoring/
COPY homework/__init__.py homework/client.py homework/leads.py ./homework/
COPY predict.py q6_test.py ./

# Uvicorn reads UVICORN_* variables itself; override with `docker run -e`.
ENV UVICORN_HOST=0.0.0.0 \
    UVICORN_PORT=9696
EXPOSE ${UVICORN_PORT}
ENTRYPOINT ["uvicorn", "predict:app"]
