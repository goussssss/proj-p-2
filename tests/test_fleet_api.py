"""Tests for the database endpoints. PostgreSQL must be running for these."""
import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

MODEL_NAME = "IntelliVue MX40"
UNKNOWN_DEVICE_ID = "00000000-0000-0000-0000-000000000000"


def get_first_device_id():
    """Take any device from the list, so the tests work with any data."""
    devices = client.get("/devices", params={"limit": 1}).json()["devices"]
    if not devices:
        pytest.skip("No devices in the database")
    return devices[0]["device_id"]


def test_list_devices():
    response = client.get("/devices", params={"limit": 3})
    body = response.json()
    assert response.status_code == 200
    assert body["count"] == len(body["devices"])
    assert body["count"] <= 3


def test_list_devices_rejects_bad_limit():
    response = client.get("/devices", params={"limit": 0})
    assert response.status_code == 422


def test_get_device_by_id():
    device_id = get_first_device_id()
    response = client.get(f"/devices/{device_id}")
    assert response.status_code == 200
    assert response.json()["device_id"] == device_id


def test_get_unknown_device_returns_404():
    response = client.get(f"/devices/{UNKNOWN_DEVICE_ID}")
    assert response.status_code == 404
    assert response.json() == {"error": "Device not found"}


def test_model_count_adds_up():
    response = client.get("/devices/model-count", params={"model_name": MODEL_NAME})
    body = response.json()
    assert response.status_code == 200
    assert body["total_devices"] == sum(item["device_count"] for item in body["hospitals"])


def test_model_count_needs_model_name():
    response = client.get("/devices/model-count")
    assert response.status_code == 422


def test_ticket_summary_adds_up():
    response = client.get("/tickets/summary")
    body = response.json()
    assert response.status_code == 200
    assert body["total_tickets"] == sum(item["ticket_count"] for item in body["by_status"])
    assert body["total_tickets"] == sum(item["ticket_count"] for item in body["by_priority"])


def test_tickets_by_department():
    response = client.get("/tickets/by-department", params={"model_name": MODEL_NAME})
    body = response.json()
    assert response.status_code == 200
    counts = [item["ticket_count"] for item in body["departments"]]
    assert counts == sorted(counts, reverse=True)


def test_maintenance_history():
    device_id = get_first_device_id()
    response = client.get(f"/maintenance/{device_id}")
    body = response.json()
    assert response.status_code == 200
    assert body["count"] == len(body["records"])


def test_maintenance_unknown_device_returns_404():
    response = client.get(f"/maintenance/{UNKNOWN_DEVICE_ID}")
    assert response.status_code == 404