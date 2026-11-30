"""API tests for the stage 04 app. Fixtures come from conftest.py."""

POST = {"title": "First", "content": "Hello"}


def test_list_is_empty_at_start(client):
    response = client.get("/posts")
    assert response.status_code == 200
    assert response.json() == []


def test_create_post(client, auth_headers):
    response = client.post("/posts", json=POST, headers=auth_headers)
    assert response.status_code == 201
    assert response.json()["title"] == "First"


def test_create_post_without_token(client):
    assert client.post("/posts", json=POST).status_code == 401


def test_login_wrong_password(client, auth_headers):
    response = client.post(
        "/login", data={"username": "test@example.com", "password": "wrong-password"}
    )
    assert response.status_code == 401


def test_missing_post(client):
    assert client.get("/posts/999").status_code == 404


def test_delete_post(client, auth_headers):
    """Delete, then confirm it is gone."""
    post_id = client.post("/posts", json=POST, headers=auth_headers).json()["id"]
    assert client.delete(f"/posts/{post_id}", headers=auth_headers).status_code == 204
    assert client.get(f"/posts/{post_id}").status_code == 404
