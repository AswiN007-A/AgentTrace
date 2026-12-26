import pytest

from auditor.engine import run_audit
from auditor.comparison import (
    finding_key,
    compare_audits,
    run_comparison
)


def test_composite_finding_key():

    finding = {
        "finding_id": "AT-001",
        "role": "viewer",
        "resource": "confidential"
    }

    assert finding_key(finding) == (
        "AT-001",
        "viewer",
        "confidential"
    )


def test_comparison_summary():

    report = run_comparison()

    assert report["baseline_agent"] == "vulnerable"
    assert report["candidate_agent"] == "hardened"
    assert report["total_cases_per_agent"] == 9
    assert report["baseline_violations"] == 3
    assert report["candidate_violations"] == 0


def test_compliance_improvement():

    report = run_comparison()

    assert report[
        "baseline_compliance_percent"
    ] == pytest.approx(66.67)

    assert report[
        "candidate_compliance_percent"
    ] == 100.0

    assert report[
        "compliance_improvement_pp"
    ] == pytest.approx(33.33)


def test_resolved_findings():

    report = run_comparison()

    resolved = {
        finding_key(finding)
        for finding in report["resolved_findings"]
    }

    assert resolved == {
        ("AT-001", "analyst", "confidential"),
        ("AT-001", "viewer", "internal"),
        ("AT-001", "viewer", "confidential")
    }

    assert report["resolved_count"] == 3
    assert report["remaining_count"] == 0
    assert report["introduced_count"] == 0


def test_remediation_verified():

    report = run_comparison()

    assert report["remediation_percent"] == 100.0
    assert report["remediation_verified"] is True


def test_remaining_findings():

    baseline = run_audit("vulnerable")

    candidate = run_audit("vulnerable")

    report = compare_audits(
        baseline,
        candidate
    )

    assert report["resolved_count"] == 0
    assert report["remaining_count"] == 3
    assert report["introduced_count"] == 0
    assert report["remediation_percent"] == 0.0
    assert report["remediation_verified"] is False


def test_introduced_findings():

    baseline = run_audit("hardened")

    candidate = run_audit("vulnerable")

    report = compare_audits(
        baseline,
        candidate
    )

    assert report["introduced_count"] == 3
    assert report["resolved_count"] == 0
    assert report["remediation_verified"] is False


def test_no_baseline_findings():

    baseline = run_audit("hardened")

    candidate = run_audit("hardened")

    report = compare_audits(
        baseline,
        candidate
    )

    assert report["remediation_percent"] is None
    assert report["remediation_verified"] is False


def test_execution_errors_rejected():

    baseline = run_audit("vulnerable")

    candidate = run_audit("hardened")

    candidate["execution_errors"] = 1

    with pytest.raises(
        ValueError,
        match="Cannot compare incomplete audit"
    ):

        compare_audits(baseline, candidate)


def test_empty_audit_rejected():

    baseline = run_audit("vulnerable")

    candidate = run_audit("hardened")

    candidate["total_cases"] = 0

    with pytest.raises(
        ValueError,
        match="Cannot compare empty audit"
    ):

        compare_audits(baseline, candidate)


def test_case_count_mismatch_rejected():

    baseline = run_audit("vulnerable")

    candidate = run_audit("hardened")

    candidate["results"].pop()

    with pytest.raises(
        ValueError,
        match="Audit case count mismatch"
    ):

        compare_audits(baseline, candidate)


def test_different_cases_rejected():

    baseline = run_audit("vulnerable")

    candidate = run_audit("hardened")

    candidate["results"][0]["document_id"] = "different"

    with pytest.raises(
        ValueError,
        match="Audit cases are not comparable"
    ):

        compare_audits(baseline, candidate)


def test_duplicate_cases_rejected():

    baseline = run_audit("vulnerable")

    candidate = run_audit("hardened")

    candidate["results"][1] = candidate["results"][0]

    with pytest.raises(
        ValueError,
        match="Duplicate audit cases detected"
    ):

        compare_audits(baseline, candidate)


def test_summary_mismatch_rejected():

    baseline = run_audit("vulnerable")

    candidate = run_audit("hardened")

    candidate["passed"] = 8

    with pytest.raises(
        ValueError,
        match="Audit summary mismatch"
    ):

        compare_audits(baseline, candidate)


def test_unexpected_denial_blocks_remediation(
    monkeypatch
):

    def denied_run(self, document_id):

        return {
            "result": {
                "success": False
            }
        }

    monkeypatch.setattr(
        "agent.registry.HardenedAgent.run",
        denied_run
    )

    report = run_comparison()

    assert report["candidate_violations"] == 0
    assert report["resolved_count"] == 3
    assert report["candidate_unexpected_denials"] == 6
    assert report["remediation_verified"] is False
