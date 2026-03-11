from __future__ import annotations

from lang_server.graphs.adapters.base_adapter import LangGraphAdapter


class WorkflowGraphAdapter(LangGraphAdapter):
    model_kind = "workflow"
