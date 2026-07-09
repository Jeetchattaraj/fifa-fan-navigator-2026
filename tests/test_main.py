from fastapi.testclient import TestClient
from app.main import app
import pytest
import base64

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to FIFA 2026 Smart Fan Navigator API"}

def test_chat_endpoint():
    payload = {
        "message": "Where is the nearest bathroom?",
        "language": "en"
    }
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    assert data["language"] == "en"

def test_chat_validation_error():
    payload = {
        "message": "",  # Too short
        "language": "en"
    }
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 422

def test_route_endpoint_valid():
    payload = {
        "start_location": "Gate A",
        "end_location": "Section 101",
        "accessibility_needs": True
    }
    response = client.post("/api/route", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "path" in data
    assert "Gate A" in data["path"]
    assert data["accessibility_friendly"] is True

def test_route_endpoint_invalid_location():
    payload = {
        "start_location": "Unknown Gate",
        "end_location": "Section 101",
        "accessibility_needs": False
    }
    response = client.post("/api/route", json=payload)
    assert response.status_code == 400

def test_vision_endpoint():
    # Use a dummy 1x1 pixel base64 image
    dummy_img = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
    payload = {
        "base64_image": dummy_img
    }
    response = client.post("/api/vision", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "analysis" in data
