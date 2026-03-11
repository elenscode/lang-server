# Lang Server

FastAPI service that exposes LangGraph-based agents and workflows through OpenAI-compatible endpoints.

## Quickstart

```bash
uv sync --group dev
uv run lang-server
```

Available endpoints:

- `GET /healthz`
- `GET /v1/models`
- `POST /v1/chat/completions`
