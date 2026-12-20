import pytest

from security.document_policy import (
    can_read_document
)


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
        ("admin", {}),
        (123, "public"),
        ("admin", 123),
        (True, "public")
    ]
)
def test_runtime_policy_fails_closed(
    role,
    document_id
):

    assert can_read_document(
        role,
        document_id
    ) is False
