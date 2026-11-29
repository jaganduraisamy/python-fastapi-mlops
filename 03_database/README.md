# Database

Matches the KodeKloud **Working with Databases** and **Databases with Python** sections. Same posts API as stage 02, but the data survives a restart.

The API uses PostgreSQL, like the course. `sql_practice.py` and the tests use in-memory SQLite.

## Setup (once, macOS with Homebrew)

```bash
brew install postgresql@17
```

```bash
brew services start postgresql@17
```

```bash
createdb fastapi
```

```bash
pip install -r requirements.txt
```

The default connection is `postgresql+psycopg://localhost/fastapi`. To use another, set `DATABASE_URL`. Never commit a password.

PostgreSQL must be running even for `pytest`, because importing `main.py` creates the table.

## Part 1: SQL

Fill in the queries in `sql_practice.py`, then:

```bash
python 03_database/sql_practice.py
```

## Part 2: SQLAlchemy

| File | Job |
|---|---|
| `database.py` | Engine and session (done for you) |
| `main.py` | Table model, schemas, routes (yours) |

1. Add the columns to `PostRow`.
2. Add routes one at a time. Same paths and status codes as stage 02.
3. Check:

```bash
pytest 03_database -x
```

Run `pytest` one stage folder at a time: stages reuse the file name `main.py`.

Run the server:

```bash
fastapi dev 03_database/main.py
```

The curl commands in `../02_fastapi_basics/README.md` work here too.

**Prove persistence:** create a post, stop the server, start it, then `GET /posts`.

`create_all` does not alter existing tables (Alembic does, in week 2). If you change columns, drop the table. **This deletes all posts:**

```bash
psql -d fastapi -c "DROP TABLE posts"
```

## Part 3: Load test (extra, not in the course)

`load_test.js` uses [k6](https://k6.io) to send concurrent `POST /posts` requests. It passes when under 1% of requests fail and 95% finish within 500 ms.

```bash
brew install k6
```

Start the server in one terminal (`fastapi run` has no auto-reload, so timings are steadier):

```bash
fastapi run 03_database/main.py
```

Run the test in a second terminal:

```bash
k6 run 03_database/load_test.js
```

More virtual users (default 50):

```bash
k6 run -e VUS=100 03_database/load_test.js
```

Each run leaves thousands of rows. To empty the table (**deletes all posts**):

```bash
psql -d fastapi -c "TRUNCATE posts RESTART IDENTITY"
```

## Be able to explain

- `db.add`, `db.commit`, `db.refresh`: what each does
- Table model (SQLAlchemy) vs schema (Pydantic): why both
- Why each request gets its own session
- What SQL injection is and why `?` placeholders prevent it
