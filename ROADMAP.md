# 2-Day Python + FastAPI Roadmap

**Goal:** by end of Day 2, one small API on GitHub that you can explain line by line.

**Be realistic:** two days gives you foundations, not job-ready depth. The KodeKloud course alone is about 19 hours of video across 10 sections, so you cannot finish all of it *and* practise. The plan below picks the essential parts and moves the rest to week 2. Budget about 10 hours per day.

**Rule:** type every example yourself. Roughly 30% watching, 70% coding.

## Before you start (30 min)

The Python that ships with macOS may be too old. Install 3.12 or newer, then:

```bash
python3.12 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install "fastapi[standard]" sqlalchemy pytest
```

## Day 1: Python fundamentals, then first API

| Time | Topic | Practice |
|---|---|---|
| 1.5h | Variables, types, strings, `if`, loops | FizzBuzz, word counter |
| 1.5h | `list`, `dict`, `set`, `tuple`, comprehensions | Group a list of records by key |
| 1.5h | Functions, `*args`/`**kwargs`, modules, imports | Split a script into two files |
| 1h | Exceptions, files, `json`, `with` | Load and save a to-do list as JSON |
| 1.5h | Classes, `__init__`, methods, inheritance, type hints, decorators (just how to read them) | `Task` class with type hints |
| 0.5h | HTTP basics: methods, status codes, JSON, path vs query parameters | Explain each aloud |
| 2.5h | KodeKloud: **Introduction, Python Setup, FastAPI Basics** | CRUD API held in memory |

Reference for the Python rows: the official tutorial, https://docs.python.org/3/tutorial/

**Day 1 check (no notes):** write a function that counts words in a file, and a `GET /items/{id}` that returns 404 when the item is missing.

## Day 2: Real API

| Time | Topic | Practice |
|---|---|---|
| 1.5h | KodeKloud: **Working with Databases** (SQL). Skim | `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `WHERE` |
| 2h | KodeKloud: **Databases with Python** (SQLAlchemy) | Move CRUD into a database. SQLite is enough if PostgreSQL setup stalls |
| 2.5h | KodeKloud: **Advanced FastAPI**: schemas, routers, env variables, JWT | Protect create and delete. Skip votes and joins for now |
| 1h | KodeKloud: **Testing** (first few lessons) | 3 tests with `TestClient` |
| 1h | KodeKloud: **Deployment** (Docker lesson only) | Dockerfile, run the API in a container |
| 1.5h | MLOps bridge (below) | `POST /predict` |
| 0.5h | Git, README, push to GitHub | No secrets or `.env` in the repo |

**Day 2 check:** a fresh clone runs by following your README, and `pytest` passes.

## MLOps bridge

Add a model-serving API, kept in its own folder (`07_mlops_serving`). A stub model is fine; the point is the serving pattern.

- `GET /health` for liveness checks
- `POST /predict` with a Pydantic input and output schema
- Load the model once at startup (FastAPI `lifespan`), not on every request
- Return a model version in the response

## Course may be older than your libraries

If code from a lesson warns or fails, check these first:

- Pydantic: `.dict()` is now `.model_dump()`; `orm_mode = True` is now `from_attributes = True`
- Heroku no longer has a free tier, so skip that lesson

## Week 2 and later

1. Rest of Advanced FastAPI (relationships, joins, votes)
2. **Database Migration** (Alembic), stage `05_alembic_migrations`
3. Rest of **Testing**
4. Model serving, stage `07_mlops_serving`. This repo ends here

## Scope

This repo covers Python basics, API development and the groundwork for MLOps.

- **Next, in a separate MLOps repo:** scikit-learn basics, MLflow tracking and model registry, pipelines, monitoring
- **Not here:** CI/CD and Kubernetes, which I cover in [platform-engineering-playground](https://github.com/jaganduraisamy/platform-engineering-playground)

## On your profile

Describe it as what it is: "Built a REST API with FastAPI, SQLAlchemy, JWT auth, tests, Docker and a model-serving endpoint." List only what you can explain in an interview.
