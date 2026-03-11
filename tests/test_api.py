from __future__ import annotations

from fastapi.testclient import TestClient

from lang_server.app import create_app


def test_list_models_returns_registered_graphs() -> None:
    client = TestClient(create_app())

    response = client.get("/v1/models")

    assert response.status_code == 200
    payload = response.json()
    model_ids = {item["id"] for item in payload["data"]}
    assert "echo-agent" in model_ids
    assert "summarize-workflow" in model_ids


def test_chat_completion_invokes_registered_agent() -> None:
    client = TestClient(create_app())

    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "echo-agent",
            "messages": [{"role": "user", "content": "hello"}],
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["object"] == "chat.completion"
    assert payload["choices"][0]["message"]["content"] == "Echo: hello"
    assert payload["usage"]["total_tokens"] >= 2


def test_chat_completion_rejects_streaming() -> None:
    client = TestClient(create_app())

    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "echo-agent",
            "stream": True,
            "messages": [{"role": "user", "content": "hello"}],
        },
    )

    assert response.status_code == 400
    payload = response.json()
    assert payload["error"]["param"] == "stream"


def test_chat_completion_rejects_unknown_model() -> None:
    client = TestClient(create_app())

    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "missing-model",
            "messages": [{"role": "user", "content": "hello"}],
        },
    )

    assert response.status_code == 400
    payload = response.json()
    assert payload["error"]["code"] == "model_not_found"


def test_chat_completion_returns_openai_style_validation_errors() -> None:
    client = TestClient(create_app())

    response = client.post(
        "/v1/chat/completions",
        json={"messages": [{"role": "user", "content": "hello"}]},
    )

    assert response.status_code == 400
    payload = response.json()
    assert payload["error"]["code"] == "validation_error"
