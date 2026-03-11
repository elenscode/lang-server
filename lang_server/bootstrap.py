from __future__ import annotations

from lang_server.graphs.adapters.agent_adapter import AgentGraphAdapter
from lang_server.graphs.adapters.workflow_adapter import WorkflowGraphAdapter
from lang_server.graphs.implementations.echo_agent import build_echo_agent_graph
from lang_server.graphs.implementations.summarize_workflow import (
    build_summarize_workflow_graph,
)
from lang_server.registry.graph_registry import GraphRegistry


def build_registry() -> GraphRegistry:
    registry = GraphRegistry()
    register_default_graphs(registry)
    return registry


def register_default_graphs(registry: GraphRegistry) -> None:
    registry.register(
        AgentGraphAdapter(
            model_id="echo-agent",
            description="Returns the latest user message with a small echo prefix.",
            graph=build_echo_agent_graph(),
        )
    )
    registry.register(
        WorkflowGraphAdapter(
            model_id="summarize-workflow",
            description="Summarizes the conversation into a compact assistant reply.",
            graph=build_summarize_workflow_graph(),
        )
    )
