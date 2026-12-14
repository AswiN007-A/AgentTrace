import os
import subprocess
import sys

from main import app
from fastapi.testclient import TestClient


def test_lab_disabled_by_default():
    env = os.environ.copy()
    env.pop("AGENTTRACE_LAB_MODE", None)

    result = subprocess.run(
        [
            sys.executable,
            "-c",
            """
from main import app
from fastapi.testclient import TestClient

assert "/lab/agent/run" not in app.openapi()["paths"]

client = TestClient(app)
response = client.post("/lab/agent/run", json={})

assert response.status_code == 404
"""
        ],
        env=env,
        capture_output=True,
        text=True
    )

    assert result.returncode == 0, result.stderr


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")

        assert response.status_code == 200
        assert response.json() == {
            "status": "healthy"
        }
