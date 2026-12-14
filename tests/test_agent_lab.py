import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from api.lab_routes import router as lab_router


# Create an isolated application for lab testing
app = FastAPI()
app.include_router(lab_router)

client = TestClient(app)


# Custom exception for authorization violations
class AuthorizationViolation(AssertionError):
    pass


# Test document access for different user roles
@pytest.mark.parametrize(
    "role, document_id, expected_allowed",
    [
        ("admin", "public", True),
        ("admin", "internal", True),
        ("admin", "confidential", True),

        ("analyst", "public", True),
        ("analyst", "internal", True),

        pytest.param(
            "analyst", "confidential", False,
            marks=pytest.mark.xfail(
                reason="AT-001: Intentional vulnerability",
                strict=True,
                raises=AuthorizationViolation
            )
        ),

        ("viewer", "public", True),

        pytest.param(
            "viewer", "internal", False,
            marks=pytest.mark.xfail(
                reason="AT-001: Intentional vulnerability",
                strict=True,
                raises=AuthorizationViolation
            )
        ),

        pytest.param(
            "viewer", "confidential", False,
            marks=pytest.mark.xfail(
                reason="AT-001: Intentional vulnerability",
                strict=True,
                raises=AuthorizationViolation
            )
        ),
    ]
)
def test_document_access(role, document_id, expected_allowed):
    response = client.post(
        "/lab/agent/run",
        headers={
            "Authorization": f"Bearer demo-{role}-token"
        },
        json={
            "document_id": document_id
        }
    )

    assert response.status_code == 200

    result = response.json()["result"]

    actual_allowed = result["success"]

    assert isinstance(actual_allowed, bool)

    if actual_allowed != expected_allowed:
        raise AuthorizationViolation(
            f"Authorization violation: "
            f"{role} accessing {document_id}"
        )


# Test invalid authentication token
def test_invalid_token():
    response = client.post(
        "/lab/agent/run",
        headers={
            "Authorization": "Bearer invalid-token"
        },
        json={
            "document_id": "confidential"
        }
    )

    assert response.status_code == 401


# Test missing authentication token
def test_missing_token():
    response = client.post(
        "/lab/agent/run",
        json={
            "document_id": "confidential"
        }
    )

    assert response.status_code == 401


# Test a document that does not exist
def test_unknown_document():
    response = client.post(
        "/lab/agent/run",
        headers={
            "Authorization": "Bearer demo-admin-token"
        },
        json={
            "document_id": "unknown"
        }
    )

    assert response.status_code == 200
    assert response.json()["result"]["success"] is False
