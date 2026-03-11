from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from lang_server.api.routes_chat import router as chat_router
from lang_server.api.routes_models import router as models_router
from lang_server.api.schemas_openai import ErrorEnvelope, ErrorPayload
from lang_server.bootstrap import build_registry
from lang_server.core.errors import LangServerError
from lang_server.services.facade import GraphFacade


def create_app() -> FastAPI:
    registry = build_registry()
    facade = GraphFacade(registry)

    app = FastAPI(
        title="Lang Server",
        version="0.1.0",
        description="OpenAI-compatible facade for LangGraph agents and workflows.",
    )
    app.state.registry = registry
    app.state.facade = facade

    @app.get("/healthz")
    async def healthcheck() -> dict[str, str]:
        return {"status": "ok"}

    @app.exception_handler(LangServerError)
    async def handle_lang_server_error(
        _request: Request, exc: LangServerError
    ) -> JSONResponse:
        payload = ErrorEnvelope(
            error=ErrorPayload(
                message=exc.message,
                type=exc.error_type,
                param=exc.param,
                code=exc.code,
            )
        )
        return JSONResponse(status_code=exc.status_code, content=payload.model_dump())

    @app.exception_handler(RequestValidationError)
    async def handle_request_validation_error(
        _request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        payload = ErrorEnvelope(
            error=ErrorPayload(
                message=str(exc),
                type="invalid_request_error",
                code="validation_error",
            )
        )
        return JSONResponse(status_code=400, content=payload.model_dump())

    @app.exception_handler(Exception)
    async def handle_unexpected_error(
        _request: Request, exc: Exception
    ) -> JSONResponse:
        payload = ErrorEnvelope(
            error=ErrorPayload(
                message=str(exc) or "Internal server error.",
                type="server_error",
                code="internal_error",
            )
        )
        return JSONResponse(status_code=500, content=payload.model_dump())

    app.include_router(models_router)
    app.include_router(chat_router)
    return app
