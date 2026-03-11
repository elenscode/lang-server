from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends

from lang_server.api.dependencies import get_facade
from lang_server.api.schemas_openai import ModelCard, ModelListResponse
from lang_server.services.facade import GraphFacade

router = APIRouter(tags=["models"])


@router.get("/v1/models", response_model=ModelListResponse)
async def list_models(
    facade: Annotated[GraphFacade, Depends(get_facade)],
) -> ModelListResponse:
    models = await facade.list_models()
    data = [
        ModelCard(
            id=model.id,
            owned_by=model.owned_by,
            metadata={
                "kind": model.kind,
                "description": model.description,
            },
        )
        for model in models
    ]
    return ModelListResponse(data=data)
