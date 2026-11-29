# Database migrations with Alembic

`create_all` creates missing tables but never changes existing ones. Alembic changes a table and keeps its data, using versioned scripts committed to Git. It is a command-line step run before the app starts, not something the API calls.

Uses the models from stage 04 and a new, empty database.

## Setup

From the repo root, with the venv active:

```bash
pip install -r requirements.txt
```

```bash
createdb fastapi_alembic
```

```bash
cd 05_alembic_migrations
```

```bash
export DATABASE_URL=postgresql+psycopg://localhost/fastapi_alembic
```

```bash
alembic init alembic
```

Stage 04 settings need `SECRET_KEY`, read from `../04_advanced_fastapi/.env` (see the stage 04 README).

In `alembic/env.py`, replace the line `target_metadata = None` with:

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "04_advanced_fastapi"))

import models  # noqa: F401  registers the tables
from config import settings
from database import Base

config.set_main_option("sqlalchemy.url", settings.database_url)
target_metadata = Base.metadata
```

## Practice 1: basics

Create the tables:

```bash
alembic revision --autogenerate -m "create users and posts"
```

```bash
alembic upgrade head
```

Add `views: Mapped[int] = mapped_column(server_default="0")` to `PostRow` in stage 04, then:

```bash
alembic revision --autogenerate -m "add views to posts"
```

```bash
alembic upgrade head
```

Undo it (**deletes the data in that column**):

```bash
alembic downgrade -1
```

When finished, either remove `views` from the model, or upgrade again and add it to `PostOut`.

- Read each generated script before applying it. A column rename can appear as drop plus add, which loses data.
- `alembic current` and `alembic history` show where the database is.
- Once Alembic manages a database, `create_all` should not also manage it.

## Practice 2: changes under traffic (later)

Old and new app versions run side by side during a deploy, so use **expand, migrate, contract**. To rename `title` to `headline`:

1. Add nullable `headline`
2. Write both columns, read the old one
3. Backfill old rows in small batches
4. Read the new column, keep writing both
5. Make `title` nullable, then stop writing it
6. Drop `title` later

PostgreSQL:

- Set `op.execute("SET lock_timeout = '2s'")` so a migration fails fast instead of queueing traffic
- Build indexes with `postgresql_concurrently=True` inside `op.get_context().autocommit_block()`
- Add foreign keys and checks as `NOT VALID`, then validate

In a pipeline: test the migration in CI, then run it once as its own deploy step, never from each app replica. Back up first.

## Be able to explain

- Schema migration vs data migration
- What `alembic_version` stores
- Why `downgrade` is not a backup
