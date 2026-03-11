from __future__ import annotations

from fastapi import Request

from lang_server.services.facade import GraphFacade


def get_facade(request: Request) -> GraphFacade:
    return request.app.state.facade
