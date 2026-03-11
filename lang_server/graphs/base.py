from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal, Protocol


@dataclass(frozen=True, slots=True)
class Message:
    role: str
    content: str
    name: str | None = None


@dataclass(frozen=True, slots=True)
class UsageInfo:
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


@dataclass(frozen=True, slots=True)
class GraphInvocation:
    model: str
    messages: list[Message]
    metadata: dict[str, Any] = field(default_factory=dict)
    request_id: str | None = None
    user: str | None = None
    tools: list[dict[str, Any]] | None = None
    params: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class GraphResult:
    output_text: str
    finish_reason: str = "stop"
    usage: UsageInfo | None = None
    raw_state: Any = None


class BaseGraphAdapter(Protocol):
    model_id: str
    model_kind: Literal["agent", "workflow"]
    description: str
    owned_by: str

    async def invoke(self, request: GraphInvocation) -> GraphResult:
        ...


def estimate_usage(messages: list[Message], output_text: str) -> UsageInfo:
    prompt_tokens = sum(len(message.content.split()) for message in messages)
    completion_tokens = len(output_text.split())
    return UsageInfo(
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        total_tokens=prompt_tokens + completion_tokens,
    )
