"""Model serving API: one champion model on /predict, others for comparison. See README.md."""

import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from database import PredictionRow, get_db
from model import VaderModel, load_hf_model, load_model

# ponytail: one shared pool; real speedup only when predict releases the GIL (torch, HTTP calls)
pool = ThreadPoolExecutor(max_workers=4)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = load_model()  # champion: serves /predict
    app.state.models = {"stub": app.state.model, "vader": VaderModel(), "hf": load_hf_model()}
    yield


app = FastAPI(title="Model serving", lifespan=lifespan)


@app.get("/health")
def health(request: Request):
    return {"status": "ok", "model_version": request.app.state.model.version}


class PredictIn(BaseModel):
    text: str = Field(min_length=1, max_length=1000)


class PredictOut(BaseModel):
    label: str
    model_version: str


class ModelResult(PredictOut):
    model: str
    latency_ms: float


class CompareOut(BaseModel):
    text: str
    agree: bool
    results: list[ModelResult]


def run(name: str, model, text: str) -> ModelResult:
    start = time.perf_counter()
    label = model.predict(text)
    latency_ms = (time.perf_counter() - start) * 1000
    return ModelResult(model=name, label=label, model_version=model.version, latency_ms=latency_ms)


def log(db: Session, text: str, results: list[ModelResult]) -> None:
    db.add_all(
        PredictionRow(text=text, label=r.label, model_version=r.model_version, latency_ms=r.latency_ms)
        for r in results
    )
    db.commit()


@app.post("/predict", response_model=PredictOut)
def predict(body: PredictIn, request: Request, db: Session = Depends(get_db)):
    result = run("stub", request.app.state.model, body.text)
    log(db, body.text, [result])
    return result


# declared before /predict/{model_name}, or "compare" would be read as a model name
@app.post("/predict/compare", response_model=CompareOut)
def compare(body: PredictIn, request: Request, db: Session = Depends(get_db)):
    models = request.app.state.models
    results = list(pool.map(lambda item: run(*item, body.text), models.items()))
    log(db, body.text, results)
    return CompareOut(
        text=body.text, agree=len({r.label for r in results}) == 1, results=results
    )


@app.post("/predict/{model_name}", response_model=ModelResult)
def predict_with(model_name: str, body: PredictIn, request: Request, db: Session = Depends(get_db)):
    model = request.app.state.models.get(model_name)
    if model is None:
        raise HTTPException(404, f"Unknown model. Choose from: {list(request.app.state.models)}")
    result = run(model_name, model, body.text)
    log(db, body.text, [result])
    return result
