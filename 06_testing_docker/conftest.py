"""Shared fixtures. pytest loads this file automatically.

    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    app.dependency_overrides[get_db] = my_function_that_yields_a_session
    yield TestClient(app)                    # code after yield is cleanup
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
    pytest.fail("TODO: client fixture in conftest.py")


@pytest.fixture
def auth_headers(client):
    """Register, log in, return {"Authorization": "Bearer <token>"}."""
    pytest.fail("TODO: auth_headers fixture in conftest.py")
