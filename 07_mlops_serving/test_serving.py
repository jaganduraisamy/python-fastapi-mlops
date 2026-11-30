import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

import main
from database import Base, PredictionRow, get_db


@pytest.fixture
def engine():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture
def client(engine):
    def test_db():
        with Session(engine) as db:
            yield db

    main.app.dependency_overrides[get_db] = test_db
    with TestClient(main.app) as client:  # "with" runs the lifespan
        yield client
    main.app.dependency_overrides.clear()


def logged(engine):
    with Session(engine) as db:
        return db.scalars(select(PredictionRow)).all()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "model_version": "stub-1"}


@pytest.mark.parametrize("text, label", [("great product", "positive"), ("terrible", "negative"), ("a box", "neutral")])
def test_predict(client, text, label):
    response = client.post("/predict", json={"text": text})
    assert response.status_code == 200
    assert response.json() == {"label": label, "model_version": "stub-1"}


@pytest.mark.parametrize("body", [{}, {"text": ""}, {"text": "x" * 1001}])
def test_predict_rejects_bad_input(client, body):
    assert client.post("/predict", json=body).status_code == 422


def test_prediction_is_logged(client, engine):
    client.post("/predict", json={"text": "good"})
    [row] = logged(engine)
    assert (row.text, row.label, row.model_version) == ("good", "positive", "stub-1")


def test_model_is_loaded_once(engine, monkeypatch):
    calls = []
    real_load = main.load_model
    monkeypatch.setattr(main, "load_model", lambda: calls.append(1) or real_load())

    def test_db():
        with Session(engine) as db:
            yield db

    main.app.dependency_overrides[get_db] = test_db
    with TestClient(main.app) as client:
        client.post("/predict", json={"text": "good"})
        client.post("/predict", json={"text": "bad"})
    main.app.dependency_overrides.clear()
    assert len(calls) == 1


# Part 2
def test_latency_is_logged(client, engine):
    client.post("/predict", json={"text": "good"})
    [row] = logged(engine)
    assert row.latency_ms is not None and row.latency_ms >= 0


# Extra: several models
def test_predict_with_named_model(client):
    response = client.post("/predict/vader", json={"text": "not good"})
    assert response.status_code == 200
    assert response.json()["label"] == "negative"  # the stub gets this one wrong
    assert client.post("/predict/nope", json={"text": "x"}).status_code == 404


def test_long_input_does_not_crash_the_transformer(client):
    assert client.post("/predict/hf", json={"text": "😀" * 1000}).status_code == 200


def test_compare_runs_all_models_and_logs_each(client, engine):
    response = client.post("/predict/compare", json={"text": "not good"})
    assert response.status_code == 200
    body = response.json()
    labels = {r["model"]: r["label"] for r in body["results"]}
    assert labels == {"stub": "positive", "vader": "negative", "hf": "negative"}
    assert body["agree"] is False
    assert {row.model_version for row in logged(engine)} == {
        "stub-1",
        "vader-3.3.2",
        "roberta-sentiment-3216a57",
    }
