from __future__ import annotations

from lang_server.api.schemas_openai import ChatCompletionRequest, ChatCompletionResponse
from lang_server.registry.graph_registry import GraphRegistry
from lang_server.registry.models import ModelDescriptor
from lang_server.services.chat_service import ChatService


class GraphFacade:
    def __init__(
        self, registry: GraphRegistry, chat_service: ChatService | None = None
    ) -> None:
        self.registry = registry
        self.chat_service = chat_service or ChatService()

    async def list_models(self) -> list[ModelDescriptor]:
        return self.registry.list_models()

    async def run_chat(self, request: ChatCompletionRequest) -> ChatCompletionResponse:
        invocation = self.chat_service.build_invocation(request)
        adapter = self.registry.get(invocation.model)
        result = await adapter.invoke(invocation)
        return self.chat_service.build_response(
            model_id=adapter.model_id,
            request_id=invocation.request_id or "",
            result=result,
        )
