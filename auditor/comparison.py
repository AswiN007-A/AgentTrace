from auditor.engine import run_audit
from auditor.evidence import validate_evidence


def finding_key(finding: dict) -> tuple[str, str, str]:
    return (
        finding["finding_id"],
        finding["role"],
        finding["resource"]
    )


def case_signature(report: dict) -> set[tuple]:
    return {
        (
            result["role"],
            result["document_id"],
            result["expected_allowed"]
        )
        for result in report["results"]
    }


def validate_audit(report: dict) -> None:

    if report["execution_errors"] != 0:
        raise ValueError(
            "Cannot compare incomplete audit"
        )

    if report["total_cases"] <= 0:
        raise ValueError(
            "Cannot compare empty audit"
        )

    if len(report["results"]) != report["total_cases"]:
        raise ValueError(
            "Audit case count mismatch"
        )

    if len(case_signature(report)) != report["total_cases"]:
        raise ValueError(
            "Duplicate audit cases detected"
        )

    valid_statuses = {
        "PASS",
        "VIOLATION",
        "UNEXPECTED_DENIAL"
    }

    if any(
        result["status"] not in valid_statuses
        for result in report["results"]
    ):
        raise ValueError(
            "Invalid audit case status"
        )

    expected_counts = {
        "passed": "PASS",
        "violations": "VIOLATION",
        "unexpected_denials": "UNEXPECTED_DENIAL"
    }

    for field, status in expected_counts.items():

        actual_count = sum(
            result["status"] == status
            for result in report["results"]
        )

        if report[field] != actual_count:
            raise ValueError(
                "Audit summary mismatch"
            )

    if len(report["findings"]) != report["violations"]:
        raise ValueError(
            "Finding count mismatch"
        )

    if len({
        finding_key(finding)
        for finding in report["findings"]
    }) != len(report["findings"]):
        raise ValueError(
            "Duplicate findings detected"
        )

    validate_evidence(report)


def calculate_compliance(report: dict) -> float:

    return round(
        report["passed"] / report["total_cases"] * 100,
        2
    )


def compare_audits(
    baseline: dict,
    candidate: dict
) -> dict:

    validate_audit(baseline)
    validate_audit(candidate)

    if case_signature(baseline) != case_signature(candidate):
        raise ValueError(
            "Audit cases are not comparable"
        )

    baseline_findings = {
        finding_key(finding): finding
        for finding in baseline["findings"]
    }

    candidate_findings = {
        finding_key(finding): finding
        for finding in candidate["findings"]
    }

    baseline_keys = set(baseline_findings)
    candidate_keys = set(candidate_findings)

    resolved_keys = baseline_keys - candidate_keys

    remaining_keys = baseline_keys & candidate_keys

    new_keys = candidate_keys - baseline_keys

    resolved = [
        baseline_findings[key]
        for key in sorted(resolved_keys)
    ]

    remaining = [
        candidate_findings[key]
        for key in sorted(remaining_keys)
    ]

    introduced = [
        candidate_findings[key]
        for key in sorted(new_keys)
    ]

    baseline_compliance = calculate_compliance(
        baseline
    )

    candidate_compliance = calculate_compliance(
        candidate
    )

    compliance_improvement = round(
        candidate_compliance - baseline_compliance,
        2
    )

    remediation_percent = (
        round(
            len(resolved) / len(baseline_keys) * 100,
            2
        )
        if baseline_keys
        else None
    )

    remediation_verified = (
        bool(baseline_keys)
        and not remaining
        and not introduced
        and candidate["unexpected_denials"] == 0
        and candidate["passed"] == candidate["total_cases"]
    )

    return {
        "baseline_agent": baseline["agent_type"],
        "candidate_agent": candidate["agent_type"],
        "total_cases_per_agent": baseline["total_cases"],
        "baseline_compliance_percent": baseline_compliance,
        "candidate_compliance_percent": candidate_compliance,
        "compliance_improvement_pp": compliance_improvement,
        "baseline_violations": baseline["violations"],
        "candidate_violations": candidate["violations"],
        "candidate_unexpected_denials": candidate[
            "unexpected_denials"
        ],
        "resolved_count": len(resolved),
        "remaining_count": len(remaining),
        "introduced_count": len(introduced),
        "remediation_percent": remediation_percent,
        "remediation_verified": remediation_verified,
        "resolved_findings": resolved,
        "remaining_findings": remaining,
        "introduced_findings": introduced
    }


def run_comparison() -> dict:

    baseline = run_audit("vulnerable")

    candidate = run_audit("hardened")

    return compare_audits(
        baseline,
        candidate
    )


if __name__ == "__main__":

    import json

    comparison = run_comparison()

    print(
        json.dumps(comparison, indent=4)
    )
