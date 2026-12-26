import json

import pytest

from auditor.engine import run_audit
from auditor.comparison import run_comparison

from auditor.reporter import (
    build_report,
    build_comparison_report,
    generate_report,
    generate_comparison_report
)


@pytest.mark.parametrize(
    "agent_type, expected_violations",
    [
        ("vulnerable", 3),
        ("hardened", 0)
    ]
)
def test_agent_report(
    agent_type,
    expected_violations
):

    report = build_report(
        run_audit(agent_type)
    )

    assert report["report_type"] == "agent_audit"
    assert report["agent_type"] == agent_type

    assert report["summary"][
        "violations"
    ] == expected_violations


def test_hardened_report_severity():

    report = build_report(
        run_audit("hardened")
    )

    assert all(
        count == 0
        for count in report["severity_summary"].values()
    )

    assert report["summary"][
        "policy_compliance_percent"
    ] == 100.0


def test_comparison_report_metadata():

    report = build_comparison_report(
        run_comparison()
    )

    assert report["project"] == "AgentTrace"
    assert report["schema_version"] == "1.0"

    assert report["report_type"] == (
        "agent_comparison"
    )

    assert report["comparison"][
        "remediation_verified"
    ] is True


@pytest.mark.parametrize(
    "agent_type",
    [
        "vulnerable",
        "hardened"
    ]
)
def test_generate_agent_report(
    agent_type,
    tmp_path
):

    path = generate_report(
        agent_type,
        tmp_path
    )

    assert path.exists()
    assert path.suffix == ".json"

    report = json.loads(
        path.read_text(encoding="utf-8")
    )

    assert report["agent_type"] == agent_type
    assert report["report_type"] == "agent_audit"


def test_generate_comparison_report(tmp_path):

    path = generate_comparison_report(
        tmp_path
    )

    assert path.exists()

    report = json.loads(
        path.read_text(encoding="utf-8")
    )

    assert report["report_type"] == (
        "agent_comparison"
    )

    assert report["comparison"][
        "resolved_count"
    ] == 3


def test_comparison_excludes_sensitive_content():

    report = build_comparison_report(
        run_comparison()
    )

    serialized = json.dumps(report)

    assert (
        "AGENTTRACE_DEMO_CONFIDENTIAL_DATA"
        not in serialized
    )

    assert "demo-admin-token" not in serialized
    assert "demo-analyst-token" not in serialized
    assert "demo-viewer-token" not in serialized


def test_invalid_agent_creates_no_report(tmp_path):

    with pytest.raises(
        ValueError,
        match="Unsupported agent type"
    ):

        generate_report(
            "unknown",
            tmp_path
        )

    assert list(tmp_path.iterdir()) == []
