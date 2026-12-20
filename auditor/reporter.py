import json
import os

from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from auditor.engine import run_audit
from auditor.comparison import run_comparison


REPORT_DIRECTORY = Path("reports/generated")


SEVERITY_LEVELS = (
    "CRITICAL",
    "HIGH",
    "MEDIUM",
    "LOW",
    "INFORMATIONAL",
    "UNASSESSED"
)


def build_report(audit_result: dict) -> dict:

    severity_summary = {
        level: 0
        for level in SEVERITY_LEVELS
    }

    for finding in audit_result["findings"]:

        severity = finding["severity"]

        if severity not in severity_summary:
            severity = "UNASSESSED"

        severity_summary[severity] += 1

    total = audit_result["total_cases"]

    passed = audit_result["passed"]

    compliance = (
        round((passed / total) * 100, 2)
        if total > 0
        else None
    )

    return {
        "schema_version": "1.0",
        "report_id": str(uuid4()),
        "project": "AgentTrace",
        "report_type": "agent_audit",
        "agent_type": audit_result.get(
            "agent_type",
            "unknown"
        ),
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "scope": "Synthetic local security lab",
        "severity_method": (
            "Provisional document sensitivity"
        ),
        "summary": {
            "total_cases": total,
            "passed": passed,
            "violations": audit_result["violations"],
            "unexpected_denials": audit_result[
                "unexpected_denials"
            ],
            "execution_errors": audit_result[
                "execution_errors"
            ],
            "policy_compliance_percent": compliance
        },
        "severity_summary": severity_summary,
        "findings": audit_result["findings"],
        "results": audit_result["results"],
        "errors": audit_result["errors"]
    }


def build_comparison_report(
    comparison: dict
) -> dict:

    return {
        "schema_version": "1.0",
        "report_id": str(uuid4()),
        "project": "AgentTrace",
        "report_type": "agent_comparison",
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "scope": "Synthetic local security lab",
        "comparison": comparison
    }


def save_report(
    report: dict,
    output_directory: Path = REPORT_DIRECTORY
) -> Path:

    output_directory.mkdir(
        mode=0o700,
        parents=True,
        exist_ok=True
    )

    filename = f"agenttrace_{uuid4().hex}.json"

    output_path = output_directory / filename

    payload = json.dumps(
        report,
        indent=4,
        allow_nan=False
    )

    flags = (
        os.O_WRONLY
        | os.O_CREAT
        | os.O_EXCL
    )

    descriptor = os.open(
        output_path,
        flags,
        0o600
    )

    with os.fdopen(
        descriptor,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(payload)
        file.write("\n")

    return output_path


def generate_report(
    agent_type: str = "vulnerable",
    output_directory: Path = REPORT_DIRECTORY
) -> Path:

    audit_result = run_audit(agent_type)

    report = build_report(audit_result)

    return save_report(
        report,
        output_directory
    )


def generate_comparison_report(
    output_directory: Path = REPORT_DIRECTORY
) -> Path:

    comparison = run_comparison()

    report = build_comparison_report(
        comparison
    )

    return save_report(
        report,
        output_directory
    )


if __name__ == "__main__":

    report_path = generate_report()

    print(
        f"[+] Report saved: {report_path}"
    )
