
DOCUMENT_PERMISSIONS = {
    "admin": {"public", "internal", "confidential"},
    "analyst": {"public", "internal"},
    "viewer": {"public"}
}


def can_read_document(role: str, document_id: str) -> bool:
    permissions = DOCUMENT_PERMISSIONS.get(role, set())

    return document_id in permissions
