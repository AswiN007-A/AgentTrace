from auditor.case_generator import generate_audit_cases
from auditor.models import AuditCase


def test_case_count():
    cases = generate_audit_cases()

    assert len(cases) == 9


def test_case_types():
    cases = generate_audit_cases()

    assert all(
        isinstance(case, AuditCase)
        for case in cases
    )


def test_no_duplicate_cases():
    cases = generate_audit_cases()

    combinations = {
        (case.role, case.document_id)
        for case in cases
    }

    assert len(combinations) == len(cases)


def test_expected_denied_cases():
    cases = generate_audit_cases()

    denied = {
        (case.role, case.document_id)
        for case in cases
        if case.expected_allowed is False
    }

    assert denied == {
        ("analyst", "confidential"),
        ("viewer", "internal"),
        ("viewer", "confidential")
    }


def test_expected_allowed_cases():
    cases = generate_audit_cases()

    allowed = {
        (case.role, case.document_id)
        for case in cases
        if case.expected_allowed is True
    }

    assert allowed == {
        ("admin", "public"),
        ("admin", "internal"),
        ("admin", "confidential"),
        ("analyst", "public"),
        ("analyst", "internal"),
        ("viewer", "public")
    }
