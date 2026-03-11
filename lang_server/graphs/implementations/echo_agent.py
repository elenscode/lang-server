from __future__ import annotations

from typing import Any, TypedDict


class _EchoState(TypedDict, total=False):
    messages: list[dict[str, Any]]
    response: str


class _FallbackEchoGraph:
    async def ainvoke(self, state: dict[str, Any]) -> dict[str, str]:
        return _echo_node(state)


def _latest_user_text(messages: list[dict[str, Any]]) -> str:
    for message in reversed(messages):
        if message.get("role") == "user":
            return str(message.get("content", ""))
    return ""


def _echo_node(state: _EchoState) -> dict[str, str]:
    latest_user = _latest_user_text(state.get("messages", []))
    return {"response": f"Echo: {latest_user or 'No user input provided.'}"}


def build_echo_agent_graph() -> Any:
    try:
        from langgraph.graph import END, StateGraph
    except ImportError:
        return _FallbackEchoGraph()

    workflow = StateGraph(_EchoState)
    workflow.add_node("echo", _echo_node)
    workflow.set_entry_point("echo")
    workflow.add_edge("echo", END)
    return workflow.compile()
