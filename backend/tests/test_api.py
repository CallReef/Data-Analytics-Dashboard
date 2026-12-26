"""Smoke tests for the analytics API."""

import os
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("DATABASE_URL", "sqlite:///./test_dashboard.db")

from fastapi.testclient import TestClient  # noqa: E402

from main import app  # noqa: E402


def test_root_endpoint_reports_the_api_version():
    with TestClient(app) as client:
        response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Data Analytics Dashboard API"
    assert response.json()["version"] == "1.0.0"


def test_openapi_schema_is_served():
    with TestClient(app) as client:
        response = client.get("/openapi.json")

    assert response.status_code == 200
    paths = list(response.json()["paths"])
    assert any(path.startswith("/api/data") for path in paths), paths
