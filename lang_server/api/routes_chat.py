from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends

from lang_server.api.dependencies import get_facade
from lang_server.api.schemas_openai import ChatCompletionRequest, ChatCompletionResponse
from lang_server.services.facade import GraphFacade

router = APIRouter(tags=["chat"])


@router.post("/v1/chat/completions", response_model=ChatCompletionResponse)
async def create_chat_completion(
    request: ChatCompletionRequest,
    facade: Annotated[GraphFacade, Depends(get_facade)],
) -> ChatCompletionResponse:
    return await facade.run_chat(request)
