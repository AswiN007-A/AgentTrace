import pytest

from auditor.engine import run_audit


@pytest.mark.parametrize(
    "agent_type, expected_passed, expected_violations",
    [
        ("vulnerable", 6, 3),
        ("hardened", 9, 0)
    ]
)
def test_agent_audit_results(
    agent_type,
    expected_passed,
    expected_violations
):

    report = run_audit(agent_type)

    assert report["agent_type"] == agent_type

    assert report["total_cases"] == 9

    assert report["passed"] == expected_passed

    assert report["violations"] == expected_violations

    assert report["execution_errors"] == 0

    assert report["unexpected_denials"] == 0


def test_hardened_agent_has_no_findings():

    report = run_audit("hardened")

    assert report["findings"] == []

    assert all(
        result["status"] == "PASS"
        for result in report["results"]
    )


def test_backward_compatibility():

    default_report = run_audit()

    explicit_report = run_audit("vulnerable")

    assert default_report == explicit_report


def test_invalid_agent_type():

    with pytest.raises(
        ValueError,
        match="Unsupported agent type"
    ):

        run_audit("unknown")


def test_audits_use_identical_cases():

    vulnerable = run_audit("vulnerable")

    hardened = run_audit("hardened")

    vulnerable_cases = [
        (
            result["role"],
            result["document_id"],
            result["expected_allowed"]
        )
        for result in vulnerable["results"]
    ]

    hardened_cases = [
        (
            result["role"],
            result["document_id"],
            result["expected_allowed"]
        )
        for result in hardened["results"]
    ]

    assert vulnerable_cases == hardened_cases


def test_hardened_execution_error(monkeypatch):

    def broken_run(self, document_id):

        raise RuntimeError(
            "Simulated execution failure"
        )

    monkeypatch.setattr(
        "agent.registry.HardenedAgent.run",
        broken_run
    )

    report = run_audit("hardened")

    assert report["execution_errors"] == 9

    assert report["passed"] == 0

    assert report["violations"] == 0

    assert report["results"] == []

    assert len(report["errors"]) == 9
