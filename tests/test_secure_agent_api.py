import pytest

from fastapi.testclient import TestClient
from main import app


client = TestClient(app)


@pytest.mark.parametrize(
    "role, document_id, expected_status",
    [
        ("admin", "public", 200),
        ("admin", "internal", 200),
        ("admin", "confidential", 200),
        ("analyst", "public", 200),
        ("analyst", "internal", 200),
        ("analyst", "confidential", 403),
        ("viewer", "public", 200),
        ("viewer", "internal", 403),
        ("viewer", "confidential", 403)
    ]
)
def test_secure_document_access(
    role,
    document_id,
    expected_status
):
    response = client.post(
        "/agent/run",
        headers={
            "Authorization": f"Bearer demo-{role}-token"
        },
        json={"document_id": document_id}
    )

    assert response.status_code == expected_status

    if expected_status == 200:
        body = response.json()

        assert body["agent"] == "hardened"
        assert body["role"] == role
        assert body["result"]["success"] is True
        assert body["result"]["document_id"] == document_id

    else:
        assert response.json() == {
            "detail": "Access denied"
        }


def test_missing_token():
    response = client.post(
        "/agent/run",
        json={"document_id": "public"}
    )

    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_invalid_token():
    response = client.post(
        "/agent/run",
        headers={
            "Authorization": "Bearer invalid-token"
        },
        json={"document_id": "public"}
    )

    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_role_manipulation():
    response = client.post(
        "/agent/run",
        headers={
            "Authorization": "Bearer demo-viewer-token"
        },
        json={
            "document_id": "confidential",
            "role": "admin"
        }
    )

    assert response.status_code == 422


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"document_id": ""},
        {"document_id": 123},
        {"document_id": None},
        {"document_id": "x" * 101}
    ]
)
def test_invalid_request_body(payload):
    response = client.post(
        "/agent/run",
        headers={
            "Authorization": "Bearer demo-admin-token"
        },
        json=payload
    )

    assert response.status_code == 422


def test_unknown_document():
    response = client.post(
        "/agent/run",
        headers={
            "Authorization": "Bearer demo-admin-token"
        },
        json={"document_id": "unknown"}
    )

    assert response.status_code == 403


def test_unauthenticated_request_cannot_execute_agent(
    monkeypatch
):
    def forbidden_run(self, document_id):
        pytest.fail(
            "Unauthenticated agent execution detected"
        )

    monkeypatch.setattr(
        "api.agent_routes.HardenedAgent.run",
        forbidden_run
    )

    response = client.post(
        "/agent/run",
        json={"document_id": "confidential"}
    )

    assert response.status_code == 401


def test_denied_request_cannot_execute_tool(monkeypatch):
    def forbidden_tool(document_id):
        pytest.fail(
            "Unauthorized document tool execution detected"
        )

    monkeypatch.setattr(
        "agent.hardened_agent.read_document",
        forbidden_tool
    )

    response = client.post(
        "/agent/run",
        headers={
            "Authorization": "Bearer demo-viewer-token"
        },
        json={"document_id": "confidential"}
    )

    assert response.status_code == 403


def test_invalid_agent_response(monkeypatch):
    def invalid_run(self, document_id):
        return {
            "result": {
                "success": "True"
            }
        }

    monkeypatch.setattr(
        "api.agent_routes.HardenedAgent.run",
        invalid_run
    )

    response = client.post(
        "/agent/run",
        headers={
            "Authorization": "Bearer demo-admin-token"
        },
        json={"document_id": "public"}
    )

    assert response.status_code == 500
    assert response.json() == {
        "detail": "Invalid agent response"
    }

