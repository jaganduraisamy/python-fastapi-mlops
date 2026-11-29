"""Run: pytest 03_database -x

Uses a throwaway in-memory SQLite database, so your PostgreSQL posts are not touched.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from database import Base, get_db
from main import app

NEW = {"title": "First", "content": "Hello"}


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)

    def test_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = test_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def create(client, **changes):
    response = client.post("/posts", json=NEW | changes)
    assert response.status_code == 201, response.text
    return response.json()


def test_create_returns_database_fields(client):
    post = create(client)
    assert post["id"] == 1
    assert post["published"] is True
    assert post["created_at"]


def test_list(client):
    assert client.get("/posts").json() == []
    first, second = create(client), create(client, title="Second")
    assert client.get("/posts").json() == [first, second]


def test_create_rejects_missing_field(client):
    assert client.post("/posts", json={"title": "No content"}).status_code == 422


def test_latest(client):
    assert client.get("/posts/latest").status_code == 404
    create(client)
    second = create(client, title="Second")
    assert client.get("/posts/latest").json() == second


def test_get_one(client):
    post = create(client)
    assert client.get(f"/posts/{post['id']}").json() == post
    assert client.get("/posts/999").status_code == 404


def test_update_is_saved(client):
    post = create(client)
    changed = NEW | {"title": "Changed", "published": False}
    assert client.put(f"/posts/{post['id']}", json=changed).status_code == 200
    saved = client.get(f"/posts/{post['id']}").json()
    assert saved["title"] == "Changed" and saved["published"] is False
    assert client.put("/posts/999", json=NEW).status_code == 404


def test_delete(client):
    post = create(client)
    assert client.delete(f"/posts/{post['id']}").status_code == 204
    assert client.get(f"/posts/{post['id']}").status_code == 404
    assert client.delete(f"/posts/{post['id']}").status_code == 404
