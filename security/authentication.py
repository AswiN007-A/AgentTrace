
# Public demonstration tokens for local testing only.
DEMO_USERS = {
    "demo-admin-token": "admin",
    "demo-analyst-token": "analyst",
    "demo-viewer-token": "viewer"
}


def authenticate(token: str) -> str | None:
    return DEMO_USERS.get(token)
