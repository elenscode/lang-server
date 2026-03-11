from __future__ import annotations

import asyncio
from typing import Any, Callable, Protocol

from lang_server.core.errors import GraphExecutionError
from lang_server.graphs.base import GraphInvocation, GraphResult, estimate_usage


class SupportsInvoke(Protocol):
    def invoke(self, state: dict[str, Any]) -> Any:
        ...


class SupportsAinvoke(Protocol):
    async def ainvoke(self, state: dict[str, Any]) -> Any:
        ...


def default_input_mapper(request: GraphInvocation) -> dict[str, Any]:
    return {
        "messages": [
            {
                "role": message.role,
                "content": message.content,
                "name": message.name,
            }
            for message in request.messages
        ],
        "metadata": request.metadata,
        "params": request.params,
        "user": request.user,
        "request_id": request.request_id,
    }


def default_output_mapper(raw_state: Any, request: GraphInvocation) -> GraphResult:
    if isinstance(raw_state, GraphResult):
        return raw_state

    output_text = ""
    if isinstance(raw_state, dict):
        for key in ("output_text", "response", "result", "content"):
            value = raw_state.get(key)
            if isinstance(value, str):
                output_text = value
                break
        if not output_text and isinstance(raw_state.get("messages"), list):
            for item in reversed(raw_state["messages"]):
                if item.get("role") == "assistant" and isinstance(item.get("content"), str):
                    output_text = item["content"]
                    break
    elif isinstance(raw_state, str):
        output_text = raw_state

    if not output_text:
        output_text = "Graph completed without returning content."

    return GraphResult(
        output_text=output_text,
        usage=estimate_usage(request.messages, output_text),
        raw_state=raw_state,
    )


class LangGraphAdapter:
    model_kind = "workflow"

    def __init__(
        self,
        *,
        model_id: str,
        description: str,
        graph: SupportsAinvoke | SupportsInvoke,
        owned_by: str = "lang-server",
        input_mapper: Callable[[GraphInvocation], dict[str, Any]] = default_input_mapper,
        output_mapper: Callable[[Any, GraphInvocation], GraphResult] = default_output_mapper,
    ) -> None:
        self.model_id = model_id
        self.description = description
        self.graph = graph
        self.owned_by = owned_by
        self.input_mapper = input_mapper
        self.output_mapper = output_mapper

    async def invoke(self, request: GraphInvocation) -> GraphResult:
        state = self.input_mapper(request)
        try:
            raw_state = await self._invoke_graph(state)
        except Exception as exc:  # pragma: no cover - defensive wrapper
            raise GraphExecutionError(str(exc)) from exc

        result = self.output_mapper(raw_state, request)
        if result.usage is None:
            return GraphResult(
                output_text=result.output_text,
                finish_reason=result.finish_reason,
                usage=estimate_usage(request.messages, result.output_text),
                raw_state=result.raw_state,
            )
        return result

    async def _invoke_graph(self, state: dict[str, Any]) -> Any:
        if hasattr(self.graph, "ainvoke"):
            return await self.graph.ainvoke(state)
        return await asyncio.to_thread(self.graph.invoke, state)
