from __future__ import annotations

from dataclasses import dataclass

import pytest

from lang_server.graphs.base import GraphInvocation, GraphResult
from lang_server.registry.graph_registry import GraphRegistry


@dataclass
class _FakeAdapter:
    model_id: str
    model_kind: str
    description: str
    owned_by: str = "tests"

    async def invoke(self, request: GraphInvocation) -> GraphResult:
        return GraphResult(output_text=request.model)


def test_registry_rejects_duplicate_model_ids() -> None:
    registry = GraphRegistry()
    adapter = _FakeAdapter(
        model_id="echo-agent",
        model_kind="agent",
        description="fake adapter",
    )

    registry.register(adapter)

    with pytest.raises(ValueError):
        registry.register(adapter)


def test_registry_lists_registered_models() -> None:
    registry = GraphRegistry()
    registry.register(
        _FakeAdapter(
            model_id="echo-agent",
            model_kind="agent",
            description="fake adapter",
        )
    )

    models = registry.list_models()

    assert len(models) == 1
    assert models[0].id == "echo-agent"
    assert models[0].kind == "agent"
