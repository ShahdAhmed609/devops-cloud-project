import pytest
from main import create_app


@pytest.fixture
def client():
    app = create_app()
    return app.test_client()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_notes_start_empty(client):
    response = client.get("/notes")
    assert response.status_code == 200
    assert response.get_json() == []


def test_add_note(client):
    response = client.post("/notes", json={"text": "learn devops"})
    assert response.status_code == 201
    assert response.get_json()["text"] == "learn devops"


def test_add_note_without_text_fails(client):
    response = client.post("/notes", json={})
    assert response.status_code == 400
