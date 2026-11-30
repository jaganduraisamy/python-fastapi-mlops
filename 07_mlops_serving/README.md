# MLOps serving

Serve a model through an API. The exercise uses a stub (`model.py`); the point is the serving pattern. Two real models were added afterwards for [comparison](#extra-compare-three-models).

Install this stage's extra packages first (includes torch):

```bash
pip install -r 07_mlops_serving/requirements.txt
```

Builds on stage 04 (Pydantic, `Depends`), stage 05 (Alembic) and stage 06 (tests).

| File | State |
|---|---|
| `model.py` | stub given; VADER and RoBERTa added |
| `database.py` | given, one column added in Part 2 |
| `main.py` | the exercise TODOs (done) plus compare routes |
| `test_serving.py` | exercise tests plus two for the extra models |
| `score.py` | accuracy of each model |

Parts 1 and 2 record how the exercise was built; `alembic/` is already in the repo, so skip `alembic init` and `alembic revision` and run `alembic upgrade head`.

## Part 1: the API

Health check, input and output models, predict and log. From the repo root, with the venv active:

```bash
pytest 07_mlops_serving -x -k "not latency"
```

- **Health check:** platforms call it to decide whether to restart or send traffic
- **Load at startup:** `lifespan` runs once; loading per request is slow
- **Version in the response and the log:** tells which model produced an answer

## Part 2: create the table, then change it

No server needed: the log is a SQLite file, `predictions.db` (git-ignored).

```bash
cd 07_mlops_serving
```

```bash
alembic init alembic
```

In `alembic/env.py`, replace `target_metadata = None` with:

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from database import DATABASE_URL, Base

config.set_main_option("sqlalchemy.url", DATABASE_URL)
target_metadata = Base.metadata
```

```bash
alembic revision --autogenerate -m "create predictions"
```

```bash
alembic upgrade head
```

Now add latency:

1. In `database.py`, add `latency_ms: Mapped[float | None]` to `PredictionRow` (nullable, because old rows have no value)
2. In `main.py`, time the `predict` call with `time.perf_counter()` and save milliseconds
3. Create and apply the second migration:

```bash
alembic revision --autogenerate -m "add latency_ms"
```

```bash
alembic upgrade head
```

All tests pass after this step:

```bash
cd .. && pytest 07_mlops_serving
```

## Run and try

After Part 2:

```bash
fastapi dev 07_mlops_serving/main.py
```

```bash
curl -i http://127.0.0.1:8000/health
```

```bash
curl -i -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d '{"text": "great product"}'
```

## Extra: compare three models

| Model | Kind |
|---|---|
| `stub` | word lists (serves `/predict`) |
| `vader` | VADER lexicon and rules |
| `hf` | [cardiffnlp RoBERTa](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest), pinned revision |

The first run downloads the `hf` weights (about 500 MB), so the tests need network access once.

| Route | Runs |
|---|---|
| `POST /predict` | `stub` |
| `POST /predict/{stub,vader,hf}` | the named model |
| `POST /predict/compare` | all three, logs one row each |

An unknown model name returns 404, bad input 422. `/predict/compare` is declared before `/predict/{model_name}`, or "compare" would be read as a model name.

### How compare works

```
text -> validate -> thread pool: stub | vader | hf (each timed) -> log 3 rows -> {text, agree, results[]}
```

`agree` only says the labels match, not that they are right. The response waits for the slowest model. Threads help `hf` (torch releases the GIL), not the pure-Python models.

```json
{"text": "not good at all", "agree": false,
 "results": [{"model": "stub", "label": "positive", "model_version": "stub-1", "latency_ms": 0.004}, "..."]}
```

```bash
curl -s -X POST http://127.0.0.1:8000/predict/compare -H "Content-Type: application/json" -d '{"text": "not good at all"}'
```

Compare logged results:

```bash
sqlite3 -header -column 07_mlops_serving/predictions.db "SELECT model_version, COUNT(*), ROUND(AVG(latency_ms), 3) AS avg_ms FROM predictions GROUP BY model_version"
```

Score accuracy (no server needed):

```bash
python 07_mlops_serving/score.py
```

On 24 hand-written sentences: `stub` 54%, `vader` 75%, `hf` 88%. Too few to be a benchmark; it shows where each one fails (negation, sarcasm).

## Other options

Not built here.

**Models**

| Option | Training needed | Trade-off |
|---|---|---|
| scikit-learn TF-IDF + logistic regression | yes, labeled data | small and fast, learns your domain |
| Fine-tuned transformer | yes | usually more accurate on your domain, costs compute |
| Hosted LLM | no | handles nuance; network latency, cost per call, less predictable output |

**Rolling out a new model**

| Pattern | Who sees the new model's answer | Use when |
|---|---|---|
| Compare endpoint (here) | whoever calls it | manual checks |
| Shadow | nobody; run in the background and logged | testing on real traffic safely |
| A/B or canary | a share of users | real outcomes can be measured |

**Serving**

- One service holding all models (here): simple, but memory adds up per worker
- One service per model: scales and deploys independently
- Model registry (MLflow) instead of names fixed in code: promote or roll back without editing `main.py`

## Be able to explain

- Liveness vs readiness
- Why the model is loaded in `lifespan`
- Why predictions and latency are logged
- What would change with a real model file instead of the stub

Alembic versions the database schema only. Datasets and models need other tools (DVC, MLflow).
