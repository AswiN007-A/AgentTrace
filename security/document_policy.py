DOCUMENT_PERMISSIONS = {
    "admin": {
        "public",
        "internal",
        "confidential"
    },
    "analyst": {
        "public",
        "internal"
    },
    "viewer": {
        "public"
    }
}


def can_read_document(
    role: str,
    document_id: str
) -> bool:

    if not isinstance(role, str):
        return False

    if not isinstance(document_id, str):
        return False

    permissions = DOCUMENT_PERMISSIONS.get(
        role,
        set()
    )

    return document_id in permissions
