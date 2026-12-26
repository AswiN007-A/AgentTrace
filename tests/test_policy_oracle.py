import pytest

from auditor.policy_oracle import (
    EXPECTED_PERMISSIONS,
    expected_access
)

from auditor.engine import run_audit

from security.document_policy import (
    DOCUMENT_PERMISSIONS,
    can_read_document
)


@pytest.mark.parametrize(
    "role, document_id, expected",
    [
        ("admin", "public", True),
        ("admin", "internal", True),
        ("admin", "confidential", True),
        ("analyst", "public", True),
        ("analyst", "internal", True),
        ("analyst", "confidential", False),
        ("viewer", "public", True),
        ("viewer", "internal", False),
        ("viewer", "confidential", False)
    ]
)
def test_independent_policy(
    role,
    document_id,
    expected
):

    assert expected_access(
        role,
        document_id
    ) is expected

    assert can_read_document(
        role,
        document_id
    ) is expected


@pytest.mark.parametrize(
    "role, document_id",
    [
        ("unknown", "public"),
        ("", "public"),
        ("ADMIN", "confidential"),
        ("admin", "unknown"),
        ("admin", ""),
        (None, "public"),
        ("admin", None),
        ([], "public"),
        ("admin", {})
    ]
)
def test_oracle_rejects_invalid_inputs(
    role,
    document_id
):

    assert expected_access(
        role,
        document_id
    ) is False


def test_oracle_mapping_is_read_only():

    with pytest.raises(TypeError):

        EXPECTED_PERMISSIONS["viewer"] = (
            frozenset({"confidential"})
        )


def test_oracle_permissions_are_immutable():

    with pytest.raises(AttributeError):

        EXPECTED_PERMISSIONS["viewer"].add(
            "confidential"
        )


def test_runtime_policy_drift(monkeypatch):

    monkeypatch.setitem(
        DOCUMENT_PERMISSIONS,
        "viewer",
        {"public", "confidential"}
    )

    assert can_read_document(
        "viewer",
        "confidential"
    ) is True

    assert expected_access(
        "viewer",
        "confidential"
    ) is False

    report = run_audit("hardened")

    assert report["violations"] == 1
    assert report["passed"] == 8
    assert report["execution_errors"] == 0

    finding = report["findings"][0]

    assert finding["finding_id"] == "AT-001"
    assert finding["role"] == "viewer"
    assert finding["resource"] == "confidential"
