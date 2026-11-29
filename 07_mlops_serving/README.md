# MLOps serving

`GET /health`, `POST /predict`, load model at startup, return model version.

## Prerequisites

- Stages 03 and 04: SQLAlchemy models, sessions, environment variables
- Stage 05: [database migrations with Alembic](../05_alembic_migrations/README.md)

**Practice:** log each `/predict` call to a table, then add a `latency_ms` column with a migration.

Alembic versions the schema only. Datasets and models need other tools (DVC, MLflow).
