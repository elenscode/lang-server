from __future__ import annotations

from lang_server.graphs.adapters.base_adapter import LangGraphAdapter


class AgentGraphAdapter(LangGraphAdapter):
    model_kind = "agent"
