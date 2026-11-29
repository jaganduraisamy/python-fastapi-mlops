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

Stage 04 settings need `SECRET_KEY`, read from `../04_advanced_fastapi/.env` (see the stage 04 README).

## Run the migrations

```bash
alembic upgrade head
```

```bash
alembic history
```

```bash
alembic current
```

`alembic check` reports whether the models and the database differ. `alembic upgrade head --sql` prints the SQL without running it.

| Order | Revision | Change |
|---|---|---|
| 1 | `0f8698b2ea3d` | create `users` and `posts` |
| 2 | `403212936153` | add `posts.views` |
| 3 | `e49020898c06` | remove `posts.views` (end of the practice) |

Undo the last one:

```bash
alembic downgrade -1
```

A downgrade that drops a column or table **deletes the data in it**.

## How this folder was created

1. `alembic init alembic`
2. In `alembic/env.py`, `target_metadata = None` was replaced with the block that loads the stage 04 models and database URL
3. For each model change: `alembic revision --autogenerate -m "message"`, read the script, then `alembic upgrade head`

To practise again, change a model in stage 04 and repeat step 3.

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
