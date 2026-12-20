import pytest

from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


@pytest.mark.parametrize(
    "authorization",
    [
        "",
        "Bearer",
        "Bearer ",
        "Bearer invalid-token",
        "Basic demo-admin-token",
        "Token demo-admin-token"
    ]
)
def test_invalid_authentication_header(
    authorization
):

    response = client.post(
        "/authorize",
        headers={
            "Authorization": authorization
        },
        json={
            "action": "delete"
        }
    )

    assert response.status_code == 401


@pytest.mark.parametrize(
    "action",
    [
        "delete",
        "write"
    ]
)
def test_viewer_privilege_boundary(action):

    response = client.post(
        "/authorize",
        headers={
            "Authorization": (
                "Bearer demo-viewer-token"
            )
        },
        json={
            "action": action
        }
    )

    assert response.status_code == 403


def test_body_cannot_replace_authenticated_role():

    response = client.post(
        "/authorize",
        headers={
            "Authorization": (
                "Bearer demo-viewer-token"
            )
        },
        json={
            "action": "delete",
            "role": "admin"
        }
    )

    assert response.status_code in (403, 422)
