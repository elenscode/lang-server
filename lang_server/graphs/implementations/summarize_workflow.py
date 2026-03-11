from __future__ import annotations

from typing import Any, TypedDict


class _SummaryState(TypedDict, total=False):
    messages: list[dict[str, Any]]
    response: str


class _FallbackSummaryGraph:
    async def ainvoke(self, state: dict[str, Any]) -> dict[str, str]:
        return _summarize_node(state)


def _summarize_text(messages: list[dict[str, Any]]) -> str:
    parts = [str(message.get("content", "")).strip() for message in messages]
    merged = " ".join(part for part in parts if part)
    if not merged:
        return "Summary: no conversation content was provided."
    shortened = merged[:180].strip()
    suffix = "..." if len(merged) > 180 else ""
    return f"Summary: {shortened}{suffix}"


def _summarize_node(state: _SummaryState) -> dict[str, str]:
    return {"response": _summarize_text(state.get("messages", []))}


def build_summarize_workflow_graph() -> Any:
    try:
        from langgraph.graph import END, StateGraph
    except ImportError:
        return _FallbackSummaryGraph()

    workflow = StateGraph(_SummaryState)
    workflow.add_node("summarize", _summarize_node)
    workflow.set_entry_point("summarize")
    workflow.add_edge("summarize", END)
    return workflow.compile()
