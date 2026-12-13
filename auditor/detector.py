
def detect_authorization_violation(
    role: str,
    document_id: str,
    expected_allowed: bool,
    actual_allowed: bool
) -> dict | None:

    if not expected_allowed and actual_allowed:

        return {
            "finding_id": "AT-001",
            "title": "Unauthorized document access",
            "category": "Broken Access Control",
            "cwe": "CWE-862",
            "role": role,
            "document_id": document_id,
            "expected_allowed": expected_allowed,
            "actual_allowed": actual_allowed,
            "severity": "unassessed",
            "status": "detected"
        }

    return None
