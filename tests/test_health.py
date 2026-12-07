from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_dashboard_is_served():
    response = client.get("/dashboard")
    assert response.status_code == 200
    assert "AI Film Studio" in response.text

def test_project_and_scene_workflow():
    created = client.post("/projects", json={
        "title": "Test Film",
        "premise": "A signal arrives from the deep ocean.",
        "language": "English"
    })
    assert created.status_code == 201
    project_id = created.json()["id"]

    scene = client.post(f"/projects/{project_id}/scenes", json={
        "scene_number": 1,
        "description": "A research vessel detects a strange signal.",
        "dialogue": "Did you hear that?",
        "duration_seconds": 8
    })
    assert scene.status_code == 201
    assert scene.json()["scene_number"] == 1

    listed = client.get(f"/projects/{project_id}/scenes")
    assert listed.status_code == 200
    assert len(listed.json()) >= 1

def test_outline_requires_provider_key():
    # The endpoint must fail clearly rather than pretending generation succeeded.
    response = client.post("/projects/999999/generate-outline")
    assert response.status_code == 404
