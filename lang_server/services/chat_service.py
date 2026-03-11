from __future__ import annotations

from time import time
from uuid import uuid4

from lang_server.api.schemas_openai import (
    ChatCompletionChoice,
    ChatCompletionRequest,
    ChatCompletionResponse,
    ResponseMessage,
    Usage,
)
from lang_server.core.errors import UnsupportedFeatureError
from lang_server.graphs.base import GraphInvocation, GraphResult, Message


class ChatService:
    def build_invocation(self, request: ChatCompletionRequest) -> GraphInvocation:
        self._validate_request(request)
        messages = [
            Message(role=message.role, content=message.content, name=message.name)
            for message in request.messages
        ]
        params = {
            "temperature": request.temperature,
            "max_tokens": request.max_tokens,
            "top_p": request.top_p,
            "n": request.n,
        }
        return GraphInvocation(
            model=request.model,
            messages=messages,
            metadata=request.metadata or {},
            request_id=f"chatcmpl-{uuid4().hex}",
            user=request.user,
            tools=request.tools,
            params={key: value for key, value in params.items() if value is not None},
        )

    def build_response(
        self,
        *,
        model_id: str,
        request_id: str,
        result: GraphResult,
    ) -> ChatCompletionResponse:
        usage = None
        if result.usage is not None:
            usage = Usage(
                prompt_tokens=result.usage.prompt_tokens,
                completion_tokens=result.usage.completion_tokens,
                total_tokens=result.usage.total_tokens,
            )

        return ChatCompletionResponse(
            id=request_id,
            created=int(time()),
            model=model_id,
            choices=[
                ChatCompletionChoice(
                    index=0,
                    message=ResponseMessage(content=result.output_text),
                    finish_reason=result.finish_reason,
                )
            ],
            usage=usage,
        )

    def _validate_request(self, request: ChatCompletionRequest) -> None:
        if request.stream:
            raise UnsupportedFeatureError(
                "Streaming is not supported in this version.",
                param="stream",
            )
        if request.n != 1:
            raise UnsupportedFeatureError(
                "Only n=1 is supported in this version.",
                param="n",
            )
        if request.tools:
            raise UnsupportedFeatureError(
                "Tool calling is not supported in this version.",
                param="tools",
            )
        if request.tool_choice not in (None, "none"):
            raise UnsupportedFeatureError(
                "tool_choice is not supported in this version.",
                param="tool_choice",
            )
