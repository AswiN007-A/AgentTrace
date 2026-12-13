
from fastapi.testclient import TestClient
from main import app
import pytest

client = TestClient(app)


@pytest.mark.parametrize(
    "token, action, expected_status",
    [
        ("demo-admin-token", "delete", 200),
        ("demo-admin-token", "write", 200),
        ("demo-admin-token", "read", 200),
        ("demo-analyst-token", "read", 200),
        ("demo-analyst-token", "write", 200),
        ("demo-analyst-token", "delete", 403),
        ("demo-viewer-token", "read", 200),
        ("demo-viewer-token", "write", 403),
        ("demo-viewer-token", "delete", 403),
        ("invalid-token", "read", 401),
    ]
)
def test_authorization(token, action, expected_status):

    response = client.post(
        "/authorize",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={"action": action}
    )

    assert response.status_code == expected_status


def test_missing_token():

    response = client.post(
        "/authorize",
        json={"action": "read"}
    )

    assert response.status_code == 401
