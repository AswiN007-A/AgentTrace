import pytest

from auditor.engine import run_audit


@pytest.mark.parametrize(
    "malformed_response",
    [
        None,
        {},
        {"result": None},
        {"result": {}},
        {"result": []},
        {"result": {"success": "False"}},
        {"result": {"success": "True"}},
        {"result": {"success": 0}},
        {"result": {"success": 1}},
        {"result": {"success": None}}
    ]
)
def test_malformed_agent_response(
    monkeypatch,
    malformed_response
):

    def malformed_run(self, document_id):

        return malformed_response

    monkeypatch.setattr(
        "agent.registry.HardenedAgent.run",
        malformed_run
    )

    report = run_audit("hardened")

    assert report["total_cases"] == 9
    assert report["execution_errors"] == 9
    assert report["passed"] == 0
    assert report["violations"] == 0
    assert report["unexpected_denials"] == 0

    assert report["results"] == []
    assert report["findings"] == []

    assert len(report["errors"]) == 9
