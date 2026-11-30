# python-fastapi-mlops

My path from Python basics to API development and MLOps. Plan: [ROADMAP.md](ROADMAP.md).

Stages 01 to 06 are complete; 07 is not complete yet. Each stage folder has its own README. Learning project, not production code.

| Folder | Stage |
|---|---|
| `00_precheck` | Setup check and warm-up exercises |
| `01_python_basics` | Core Python |
| `02_fastapi_basics` | Routes, Pydantic, in-memory CRUD |
| `03_database` | SQL, SQLAlchemy, PostgreSQL, k6 load test |
| `04_advanced_fastapi` | Routers, settings, JWT |
| `05_alembic_migrations` | Schema migrations with Alembic |
| `06_testing_docker` | pytest and Docker |
| `07_mlops_serving` | `/health` and `/predict` |

## Setup

Needs Python 3.12+. Stages 03 and 04 also need PostgreSQL to run the server.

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

The stage 03 tests need PostgreSQL running; see [its README](03_database/README.md).
