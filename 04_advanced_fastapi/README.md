# Advanced FastAPI

Matches the KodeKloud **Advanced FastAPI** section: schemas, routers, query parameters, environment variables, users and JWT. Votes and joins are left for later.

Two libraries differ from older course videos: `pwdlib` replaces `passlib`, and `pyjwt` replaces `python-jose`.

## Setup

```bash
pip install -r requirements.txt
```

A new database, because the `posts` table gains a column:

```bash
createdb fastapi_auth
```

```bash
cp 04_advanced_fastapi/.env.example 04_advanced_fastapi/.env
```

Generate a secret and paste it as `SECRET_KEY` in `.env`. `.env` is git-ignored: never commit it.

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## Files, in reading and building order

| Step | File | What it holds |
|---|---|---|
| 1 | `config.py`, `database.py`, `main.py` | Settings, session, app wiring |
| 2 | `models.py` | `users` and `posts` tables, `owner_id` foreign key |
| 3 | `schemas.py` | Input and output models |
| 4 | `routers/users.py` | Register, get user. Uses `hash_password` from `security.py` |
| 5 | `security.py`, `routers/auth.py` | Verify password, create token, login |
| 6 | `security.py` | `get_current_user` |
| 7 | `routers/posts.py` | CRUD, protected, with `limit`, `skip`, `search` |

## Routes

| Route | Login? | Result |
|---|---|---|
| `POST /users` | no | 201, user without password. 409 if email exists |
| `GET /users/{user_id}` | no | user, or 404 |
| `POST /login` | no | form `username` (the email) and `password`. Token, or 401 |
| `GET /posts?limit=10&skip=0&search=` | no | list. `limit` at most 100 |
| `GET /posts/{post_id}` | no | post, or 404 |
| `POST /posts` | yes | 201, owned by the caller |
| `PUT /posts/{post_id}` | yes | owner only, else 403 |
| `DELETE /posts/{post_id}` | yes | 204, owner only, else 403 |

No token or a bad token gives 401.

## Check

```bash
pytest 04_advanced_fastapi -x
```

10 tests. They need no PostgreSQL and no `.env`.

## Run and try

```bash
fastapi dev 04_advanced_fastapi/main.py
```

Easiest: open http://127.0.0.1:8000/docs, register, then use **Authorize**.

With curl:

```bash
curl -i -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d '{"email": "me@example.com", "password": "practice-pass-1"}'
```

```bash
curl -i -X POST http://127.0.0.1:8000/login -d "username=me@example.com&password=practice-pass-1"
```

Copy `access_token` from the reply:

```bash
TOKEN=paste-token-here
```

```bash
curl -i -X POST http://127.0.0.1:8000/posts -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -d '{"title": "First", "content": "Hello"}'
```

```bash
curl -i "http://127.0.0.1:8000/posts?limit=5&search=Fir"
```

```bash
curl -i -X DELETE http://127.0.0.1:8000/posts/1 -H "Authorization: Bearer $TOKEN"
```

## Be able to explain

- Hashing vs encryption, and why passwords are hashed
- What is inside a JWT, and why anyone can read it but not change it
- 401 vs 403
- Why secrets live in environment variables
- What a dependency (`Depends`) does
