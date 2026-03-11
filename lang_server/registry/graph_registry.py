from __future__ import annotations

from lang_server.core.errors import ModelNotFoundError
from lang_server.graphs.base import BaseGraphAdapter
from lang_server.registry.models import ModelDescriptor


class GraphRegistry:
    def __init__(self) -> None:
        self._adapters: dict[str, BaseGraphAdapter] = {}

    def register(self, adapter: BaseGraphAdapter) -> None:
        if adapter.model_id in self._adapters:
            raise ValueError(f"Model '{adapter.model_id}' is already registered.")
        self._adapters[adapter.model_id] = adapter

    def get(self, model_id: str) -> BaseGraphAdapter:
        adapter = self._adapters.get(model_id)
        if adapter is None:
            raise ModelNotFoundError(model_id)
        return adapter

    def list_models(self) -> list[ModelDescriptor]:
        return [
            ModelDescriptor(
                id=adapter.model_id,
                kind=adapter.model_kind,
                description=adapter.description,
                owned_by=adapter.owned_by,
            )
            for adapter in self._adapters.values()
        ]
