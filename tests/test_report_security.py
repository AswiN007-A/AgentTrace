import json

import pytest

from auditor.engine import run_audit

from auditor.reporter import (
    build_report,
    build_comparison_report,
    generate_comparison_report
)

from auditor.comparison import run_comparison


@pytest.mark.parametrize(
    "agent_type",
    ["vulnerable", "hardened"]
)
def test_agent_report_excludes_document_content(
    agent_type
):

    report = build_report(
        run_audit(agent_type)
    )

    serialized = json.dumps(report)

    assert (
        "AGENTTRACE_DEMO_CONFIDENTIAL_DATA"
        not in serialized
    )

    assert (
        "Synthetic internal project information."
        not in serialized
    )

    assert (
        "Welcome to the AgentTrace training lab."
        not in serialized
    )


def test_exception_message_not_exposed(
    monkeypatch
):

    marker = "SYNTHETIC_PRIVATE_ERROR_MARKER"

    def broken_run(self, document_id):

        raise RuntimeError(marker)

    monkeypatch.setattr(
        "agent.registry.HardenedAgent.run",
        broken_run
    )

    audit = run_audit("hardened")

    report = build_report(audit)

    serialized = json.dumps(report)

    assert marker not in serialized

    assert report["summary"][
        "execution_errors"
    ] == 9

    assert all(
        error["error_type"] == "RuntimeError"
        for error in report["errors"]
    )


def test_comparison_report_contains_no_credentials():

    report = build_comparison_report(
        run_comparison()
    )

    serialized = json.dumps(report)

    credentials = [
        "demo-admin-token",
        "demo-analyst-token",
        "demo-viewer-token"
    ]

    assert all(
        credential not in serialized
        for credential in credentials
    )


def test_failed_comparison_creates_no_report(
    monkeypatch,
    tmp_path
):

    def broken_run(self, document_id):

        raise RuntimeError(
            "Simulated failure"
        )

    monkeypatch.setattr(
        "agent.registry.HardenedAgent.run",
        broken_run
    )

    with pytest.raises(
        ValueError,
        match="Cannot compare incomplete audit"
    ):

        generate_comparison_report(tmp_path)

    assert list(tmp_path.iterdir()) == []
