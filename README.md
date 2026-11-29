# python-fastapi-mlops

My path from Python basics to API development and MLOps. Plan: [ROADMAP.md](ROADMAP.md).

| Folder | Stage |
|---|---|
| `00_precheck` | Setup check and warm-up exercises |
| `01_python_basics` | Core Python |
| `02_fastapi_basics` | Routes, Pydantic, in-memory CRUD |
| `03_database` | SQL, SQLAlchemy, PostgreSQL, k6 load test |
| `04_advanced_fastapi` | Routers, settings, JWT |
| `05_testing_docker` | pytest and Docker |
| `06_mlops_serving` | `/health` and `/predict` |

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python 00_precheck/check_setup.py
```
