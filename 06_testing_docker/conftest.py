"""Shared fixtures. pytest loads this file automatically.

`dependency_overrides` swaps the app's database for an in-memory SQLite one.
"""

import os
import sys
from pathlib import Path

# make the stage 04 app importable, with a test-only secret
sys.path.insert(0, str(Path(__file__).parent.parent / "04_advanced_fastapi"))
os.environ["SECRET_KEY"] = "test-only-secret-key-0123456789abcdef"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from database import Base, get_db
from main import app


@pytest.fixture
def client():
    """TestClient with a fresh in-memory database."""
    # StaticPool: one shared connection, otherwise each one gets its own empty database
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)

    def test_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = test_db
    # no "with": the app's lifespan would try to reach the real database
    yield TestClient(app)
    app.dependency_overrides.clear()
    engine.dispose()


@pytest.fixture
def auth_headers(client):
    """Register, log in, return {"Authorization": "Bearer <token>"}."""
    email, password = "test@example.com", "test-password-123"
    assert client.post("/users", json={"email": email, "password": password}).status_code == 201
    response = client.post("/login", data={"username": email, "password": password})
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}
