from __future__ import annotations


class LangServerError(Exception):
    def __init__(
        self,
        message: str,
        *,
        status_code: int,
        error_type: str,
        param: str | None = None,
        code: str | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.error_type = error_type
        self.param = param
        self.code = code


class ModelNotFoundError(LangServerError):
    def __init__(self, model: str) -> None:
        super().__init__(
            f"Model '{model}' not found.",
            status_code=400,
            error_type="invalid_request_error",
            param="model",
            code="model_not_found",
        )


class UnsupportedFeatureError(LangServerError):
    def __init__(self, message: str, *, param: str | None = None) -> None:
        super().__init__(
            message,
            status_code=400,
            error_type="invalid_request_error",
            param=param,
            code="unsupported_feature",
        )


class GraphExecutionError(LangServerError):
    def __init__(self, message: str = "Graph execution failed.") -> None:
        super().__init__(
            message,
            status_code=500,
            error_type="server_error",
            code="graph_execution_failed",
        )
