
ROLE_PERMISSIONS = {
    "admin": {"read", "write", "delete"},
    "analyst": {"read", "write"},
    "viewer": {"read"}
}


def is_authorized(role: str, action: str) -> bool:
    permissions = ROLE_PERMISSIONS.get(role, set())
    return action in permissions

