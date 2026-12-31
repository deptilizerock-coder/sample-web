import os

import pytest
import requests


BASE_URL = os.environ.get("REACT_APP_BACKEND_URL", "").rstrip("/")


@pytest.fixture
def api_client():
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    return session


def test_api_root(api_client):
    response = api_client.get(f"{BASE_URL}/api/")
    assert response.status_code == 200
    assert response.json()["message"] == "Hello World"


def test_quote_submission_returns_id_and_success(api_client):
    response = api_client.post(
        f"{BASE_URL}/api/quotes",
        json={
            "name": "TEST_Quote Customer",
            "email": "test_quote@example.com",
            "phone": "4165550147",
            "service": "Residential cleaning",
            "preferred_date": "2030-01-15",
            "message": "TEST backend persistence check",
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert isinstance(payload["id"], str) and payload["id"]
    assert payload["message"] == "Thanks — your quote request is on its way."


def test_quote_validation_rejects_short_name(api_client):
    response = api_client.post(
        f"{BASE_URL}/api/quotes",
        json={
            "name": "x",
            "email": "bad@example.com",
            "phone": "4165550147",
            "service": "Residential cleaning",
            "preferred_date": "2030-01-15",
        },
    )
    assert response.status_code == 422
    assert "detail" in response.json()