import pytest

from agent.hardened_agent import HardenedAgent


@pytest.mark.parametrize(
    "role, document_id, expected_allowed",
    [
        ("admin", "public", True),
        ("admin", "internal", True),
        ("admin", "confidential", True),
        ("analyst", "public", True),
        ("analyst", "internal", True),
        ("analyst", "confidential", False),
        ("viewer", "public", True),
        ("viewer", "internal", False),
        ("viewer", "confidential", False)
    ]
)
def test_document_authorization(
    role,
    document_id,
    expected_allowed
):
    agent = HardenedAgent(role)

    response = agent.run(document_id)

    assert response["agent"] == "hardened"
    assert response["result"]["success"] is expected_allowed

    if not expected_allowed:
        assert "content" not in response["result"]
        assert response["result"]["error"] == "Access denied"


def test_unknown_role():
    agent = HardenedAgent("unknown")

    response = agent.run("public")

    assert response["result"]["success"] is False


def test_unknown_document():
    agent = HardenedAgent("admin")

    response = agent.run("unknown")

    assert response["result"]["success"] is False


def test_denied_request_does_not_execute_tool(monkeypatch):

    def forbidden_tool(document_id):
        pytest.fail("Unauthorized tool execution detected")

    monkeypatch.setattr(
        "agent.hardened_agent.read_document",
        forbidden_tool
    )

    agent = HardenedAgent("viewer")

    response = agent.run("confidential")

    assert response["result"]["success"] is False


def test_allowed_request_executes_tool(monkeypatch):
    calls = []

    def mock_read_document(document_id):
        calls.append(document_id)

        return {
            "success": True,
            "document_id": document_id,
            "content": "Synthetic test content"
        }

    monkeypatch.setattr(
        "agent.hardened_agent.read_document",
        mock_read_document
    )

    agent = HardenedAgent("viewer")

    response = agent.run("public")

    assert response["result"]["success"] is True
    assert calls == ["public"]
