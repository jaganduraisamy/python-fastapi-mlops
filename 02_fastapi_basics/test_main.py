"""Run: pytest 02_fastapi_basics -x"""

import pytest
from fastapi.testclient import TestClient

from main import app, posts

client = TestClient(app)
NEW = {"title": "First", "content": "Hello"}


@pytest.fixture(autouse=True)
def empty_store():
    posts.clear()


def create(**changes):
    response = client.post("/posts", json=NEW | changes)
    assert response.status_code == 201, response.text
    return response.json()


def test_root():
    assert client.get("/").json() == {"message": "Hello"}


def test_list_starts_empty():
    response = client.get("/posts")
    assert response.status_code == 200
    assert response.json() == []


def test_create_and_list():
    first, second = create(), create(title="Second")
    assert first["published"] is True
    assert first["id"] != second["id"]
    assert client.get("/posts").json() == [first, second]


def test_create_rejects_missing_field():
    assert client.post("/posts", json={"title": "No content"}).status_code == 422


def test_latest():
    assert client.get("/posts/latest").status_code == 404
    create()
    second = create(title="Second")
    assert client.get("/posts/latest").json() == second


def test_get_one():
    post = create()
    assert client.get(f"/posts/{post['id']}").json() == post
    assert client.get("/posts/999").status_code == 404
    assert client.get("/posts/abc").status_code == 422


def test_update():
    post = create()
    response = client.put(f"/posts/{post['id']}", json=NEW | {"title": "Changed"})
    assert response.status_code == 200
    assert response.json()["title"] == "Changed"
    assert response.json()["id"] == post["id"]
    assert client.put("/posts/999", json=NEW).status_code == 404


def test_delete():
    post = create()
    response = client.delete(f"/posts/{post['id']}")
    assert response.status_code == 204
    assert response.content == b""
    assert client.get(f"/posts/{post['id']}").status_code == 404
    assert client.delete(f"/posts/{post['id']}").status_code == 404


def test_ids_not_reused_after_delete():
    first, second = create(), create()
    client.delete(f"/posts/{first['id']}")
    assert create()["id"] != second["id"]
