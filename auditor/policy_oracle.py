from types import MappingProxyType


EXPECTED_PERMISSIONS = MappingProxyType({
    "admin": frozenset({
        "public",
        "internal",
        "confidential"
    }),
    "analyst": frozenset({
        "public",
        "internal"
    }),
    "viewer": frozenset({
        "public"
    })
})


EXPECTED_DOCUMENTS = (
    "public",
    "internal",
    "confidential"
)


def expected_access(
    role: str,
    document_id: str
) -> bool:

    if not isinstance(role, str):
        return False

    if not isinstance(document_id, str):
        return False

    permissions = EXPECTED_PERMISSIONS.get(
        role,
        frozenset()
    )

    return document_id in permissions
