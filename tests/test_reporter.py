import json

from datetime import datetime, timedelta
from uuid import UUID

import pytest

from auditor.engine import run_audit
from auditor.reporter import build_report, save_report


def test_report_metadata():
    report = build_report(run_audit())

    assert report["project"] == "AgentTrace"
    assert report["schema_version"] == "1.0"
    assert report["scope"] == "Synthetic local security lab"


def test_report_id():
    report = build_report(run_audit())

    identifier = UUID(report["report_id"])

    assert identifier.version == 4


def test_report_timestamp():
    report = build_report(run_audit())

    timestamp = datetime.fromisoformat(
        report["generated_at"]
    )

    assert timestamp.utcoffset() == timedelta(0)


def test_report_summary():
    report = build_report(run_audit())

    assert report["summary"]["total_cases"] == 9
    assert report["summary"]["passed"] == 6
    assert report["summary"]["violations"] == 3
    assert report["summary"]["execution_errors"] == 0


def test_severity_summary():
    report = build_report(run_audit())

    assert report["severity_summary"] == {
        "CRITICAL": 0,
        "HIGH": 2,
        "MEDIUM": 1,
        "LOW": 0,
        "INFORMATIONAL": 0,
        "UNASSESSED": 0
    }


def test_policy_compliance():
    report = build_report(run_audit())

    assert report["summary"][
        "policy_compliance_percent"
    ] == pytest.approx(66.67)


def test_empty_audit():
    audit_result = {
        "total_cases": 0,
        "passed": 0,
        "violations": 0,
        "unexpected_denials": 0,
        "execution_errors": 0,
        "findings": [],
        "results": [],
        "errors": []
    }

    report = build_report(audit_result)

    assert report["summary"][
        "policy_compliance_percent"
    ] is None


def test_save_report(tmp_path):
    report = build_report(run_audit())

    output_path = save_report(report, tmp_path)

    assert output_path.exists()
    assert output_path.suffix == ".json"

    saved_report = json.loads(
        output_path.read_text(encoding="utf-8")
    )

    assert saved_report == report


def test_unique_report_files(tmp_path):
    report = build_report(run_audit())

    first = save_report(report, tmp_path)
    second = save_report(report, tmp_path)

    assert first != second
    assert first.exists()
    assert second.exists()


def test_report_excludes_document_content():
    report = build_report(run_audit())
    serialized = json.dumps(report)

    assert "AGENTTRACE_DEMO_CONFIDENTIAL_DATA" not in serialized
    assert "demo-admin-token" not in serialized
    assert "demo-analyst-token" not in serialized
    assert "demo-viewer-token" not in serialized

