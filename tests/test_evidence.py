import pytest

from auditor.engine import run_audit

from auditor.evidence import validate_evidence

from auditor.comparison import compare_audits


@pytest.mark.parametrize(
    "agent_type",
    ["vulnerable", "hardened"]
)
def test_valid_evidence(agent_type):

    report = run_audit(agent_type)

    assert validate_evidence(report) is None


@pytest.mark.parametrize(
    "field, value",
    [
        ("expected_allowed", "False"),
        ("actual_allowed", "True"),
        ("actual_allowed", 1),
        ("expected_allowed", None)
    ]
)
def test_invalid_evidence_boolean(
    field,
    value
):

    report = run_audit("hardened")

    report["results"][0][field] = value

    with pytest.raises(
        ValueError,
        match="Invalid evidence Boolean"
    ):

        validate_evidence(report)


def test_misleading_pass_status():

    report = run_audit("hardened")

    report["results"][0]["actual_allowed"] = False

    with pytest.raises(
        ValueError,
        match="Evidence status mismatch"
    ):

        validate_evidence(report)


def test_unrelated_finding():

    report = run_audit("vulnerable")

    report["findings"][0]["resource"] = "public"

    with pytest.raises(
        ValueError,
        match="Finding does not match violation"
    ):

        validate_evidence(report)


def test_missing_finding():

    report = run_audit("vulnerable")

    report["findings"].pop()

    with pytest.raises(
        ValueError,
        match="Missing violation evidence"
    ):

        validate_evidence(report)


def test_invalid_finding_evidence():

    report = run_audit("vulnerable")

    report["findings"][0]["actual_allowed"] = False

    with pytest.raises(
        ValueError,
        match="Invalid finding evidence"
    ):

        validate_evidence(report)


def test_hidden_execution_error():

    report = run_audit("hardened")

    report["errors"].append({
        "error_type": "RuntimeError"
    })

    with pytest.raises(
        ValueError,
        match="Unexpected error records"
    ):

        validate_evidence(report)


def test_duplicate_case_identity():

    report = run_audit("hardened")

    report["results"].append(
        report["results"][0].copy()
    )

    with pytest.raises(
        ValueError,
        match="Duplicate case identity"
    ):

        validate_evidence(report)


def test_comparison_rejects_false_pass():

    baseline = run_audit("vulnerable")

    candidate = run_audit("hardened")

    candidate["results"][0]["actual_allowed"] = False

    with pytest.raises(
        ValueError,
        match="Evidence status mismatch"
    ):

        compare_audits(
            baseline,
            candidate
        )


def test_invalid_finding_identifier():

    report = run_audit("vulnerable")

    report["findings"][0]["finding_id"] = "UNKNOWN"

    with pytest.raises(
        ValueError,
        match="Unsupported finding identifier"
    ):

        validate_evidence(report)


def test_invalid_finding_cwe():

    report = run_audit("vulnerable")

    report["findings"][0]["cwe"] = "UNKNOWN"

    with pytest.raises(
        ValueError,
        match="Finding CWE mismatch"
    ):

        validate_evidence(report)
