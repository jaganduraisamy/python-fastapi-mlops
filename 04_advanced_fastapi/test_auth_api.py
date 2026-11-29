"""Run: pytest 04_advanced_fastapi -x

Uses in-memory SQLite and a test-only secret. Needs no PostgreSQL and no .env.
"""

import os

os.environ["SECRET_KEY"] = "test-only-secret-key-0123456789abcdef"

from datetime import datetime, timedelta, timezone

import jwt
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from database import Base, get_db
from main import app
from models import UserRow

PASSWORD = "practice-pass-1"
NEW = {"title": "First", "content": "Hello"}


@pytest.fixture
def engine():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    return engine


@pytest.fixture
def client(engine):
    def test_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = test_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def register(client, email="a@example.com"):
    return client.post("/users", json={"email": email, "password": PASSWORD})


def auth(client, email="a@example.com"):
    """Register, log in, return the Authorization header."""
    assert register(client, email).status_code == 201
    response = client.post("/login", data={"username": email, "password": PASSWORD})
    assert response.status_code == 200, response.text
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def create(client, headers, **changes):
    response = client.post("/posts", json=NEW | changes, headers=headers)
    assert response.status_code == 201, response.text
    return response.json()


def test_register_hides_password(client):
    response = register(client)
    assert response.status_code == 201, response.text
    assert set(response.json()) == {"id", "email", "created_at"}
    assert client.get(f"/users/{response.json()['id']}").status_code == 200
    assert client.get("/users/999").status_code == 404


def test_password_is_stored_hashed(client, engine):
    register(client)
    with Session(engine) as db:
        stored = db.scalars(select(UserRow)).one().password_hash
    assert stored and PASSWORD not in stored


def test_register_validation(client):
    register(client)
    assert register(client).status_code == 409
    bad = {"email": "not-an-email", "password": PASSWORD}
    assert client.post("/users", json=bad).status_code == 422
    short = {"email": "b@example.com", "password": "short"}
    assert client.post("/users", json=short).status_code == 422


def test_login(client):
    register(client)
    good = client.post("/login", data={"username": "a@example.com", "password": PASSWORD})
    assert good.status_code == 200, good.text
    assert good.json()["token_type"] == "bearer"
    for username, password in [("a@example.com", "wrong-pass"), ("x@example.com", PASSWORD)]:
        response = client.post("/login", data={"username": username, "password": password})
        assert response.status_code == 401


def test_writes_need_a_token(client):
    assert client.post("/posts", json=NEW).status_code == 401
    assert client.put("/posts/1", json=NEW).status_code == 401
    assert client.delete("/posts/1").status_code == 401
    bad = {"Authorization": "Bearer not-a-token"}
    assert client.post("/posts", json=NEW, headers=bad).status_code == 401


def test_expired_and_forged_tokens_rejected(client):
    register(client)
    past = datetime.now(timezone.utc) - timedelta(minutes=1)
    future = datetime.now(timezone.utc) + timedelta(minutes=5)
    expired = jwt.encode({"sub": "1", "exp": past}, os.environ["SECRET_KEY"], algorithm="HS256")
    forged = jwt.encode({"sub": "1", "exp": future}, "x" * 40, algorithm="HS256")
    for token in (expired, forged):
        headers = {"Authorization": f"Bearer {token}"}
        assert client.post("/posts", json=NEW, headers=headers).status_code == 401


def test_create_sets_owner(client):
    headers = auth(client)
    post = create(client, headers, owner_id=999)  # extra field must be ignored
    assert post["owner_id"] == 1
    assert client.get(f"/posts/{post['id']}").json() == post
    assert client.get("/posts/999").status_code == 404


def test_limit_skip_search(client):
    headers = auth(client)
    for title in ("Docker", "Python", "Docker again"):
        create(client, headers, title=title)

    def titles(query):
        return [post["title"] for post in client.get(f"/posts{query}").json()]

    assert titles("?limit=2") == ["Docker", "Python"]
    assert titles("?limit=2&skip=2") == ["Docker again"]
    assert titles("?search=Docker") == ["Docker", "Docker again"]
    assert client.get("/posts?limit=1000").status_code == 422


def test_owner_can_update_and_delete(client):
    headers = auth(client)
    post = create(client, headers)
    response = client.put(f"/posts/{post['id']}", json=NEW | {"title": "Changed"}, headers=headers)
    assert response.json()["title"] == "Changed"
    assert client.delete(f"/posts/{post['id']}", headers=headers).status_code == 204
    assert client.delete(f"/posts/{post['id']}", headers=headers).status_code == 404


def test_others_cannot_change_my_post(client):
    post = create(client, auth(client))
    other = auth(client, "b@example.com")
    assert client.put(f"/posts/{post['id']}", json=NEW, headers=other).status_code == 403
    assert client.delete(f"/posts/{post['id']}", headers=other).status_code == 403
    assert client.get(f"/posts/{post['id']}").status_code == 200
