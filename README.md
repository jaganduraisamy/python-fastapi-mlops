# python-fastapi-mlops

Python basics and API development with FastAPI, as groundwork for MLOps. Plan and scope: [ROADMAP.md](ROADMAP.md).

All stages are complete. The optional Docker Compose part of stage 06 has not been run. Each stage folder has its own README. Learning project, not production code.

| Folder | Stage |
|---|---|
| `00_precheck` | Setup check and warm-up exercises |
| `01_python_basics` | Core Python |
| `02_fastapi_basics` | Routes, Pydantic, in-memory CRUD |
| `03_database` | SQL, SQLAlchemy, PostgreSQL, k6 load test |
| `04_advanced_fastapi` | Routers, settings, JWT |
| `05_alembic_migrations` | Schema migrations with Alembic |
| `06_testing_docker` | pytest and Docker |
| `07_mlops_serving` | Model serving: `/health`, `/predict`, three sentiment models compared |

## What it covers

- Python fundamentals
- REST API with FastAPI and Pydantic
- PostgreSQL with SQLAlchemy, Alembic migrations, a k6 load test
- Users, password hashing and JWT auth
- pytest and a Dockerfile
- Model serving: load at startup, versioned and logged predictions, three sentiment models compared

CI/CD and Kubernetes are in [platform-engineering-playground](https://github.com/jaganduraisamy/platform-engineering-playground). Model training and MLflow come next in a separate MLOps repo.

## Setup

Needs Python 3.12+. Stages 03 to 05 need PostgreSQL, and stage 06 needs Docker for the image.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python 00_precheck/check_setup.py
```

## Tests

Run one stage at a time, because stages reuse module names:

```bash
pytest 02_fastapi_basics
```

```bash
pytest 03_database
```

```bash
pytest 04_advanced_fastapi
```

```bash
pytest 06_testing_docker
```

Stage 07 needs its own packages (see [its README](07_mlops_serving/README.md)):

```bash
pip install -r 07_mlops_serving/requirements.txt
pytest 07_mlops_serving
```

The stage 03 tests need PostgreSQL running; see [its README](03_database/README.md).
