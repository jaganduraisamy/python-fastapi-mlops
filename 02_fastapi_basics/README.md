# FastAPI basics

Matches the KodeKloud **FastAPI Basics** section. Build a posts CRUD API held in memory.

## Run

From the repo root, with the venv active:

```bash
fastapi dev 02_fastapi_basics/main.py
```

Open http://127.0.0.1:8000/docs and try each route there (or use Postman).

## Build, one route at a time

| Step | Route | Returns |
|---|---|---|
| 1 | `GET /` | `{"message": "Hello"}` |
| 2 | `GET /posts` | list of posts |
| 3 | `POST /posts` | the new post with its `id`, status 201 |
| 4 | `GET /posts/latest` | newest post, 404 if none |
| 5 | `GET /posts/{post_id}` | one post, 404 if missing |
| 6 | `PUT /posts/{post_id}` | updated post, 404 if missing |
| 7 | `DELETE /posts/{post_id}` | empty body, status 204, 404 if missing |

## Check

```bash
pytest 02_fastapi_basics -x
```

`-x` stops at the first failure. Fix, save, run again until all pass.

## Try with curl

Start the server first, then run these from a second terminal, top to bottom. `-i` shows the status code. Data is lost on restart, so create a post before reading it. Ids start at 1.

`GET /` (200)

```bash
curl -i http://127.0.0.1:8000/
```

`GET /posts` (200)

```bash
curl -i http://127.0.0.1:8000/posts
```

`POST /posts` (201)

```bash
curl -i -X POST http://127.0.0.1:8000/posts -H "Content-Type: application/json" -d '{"title": "First", "content": "Hello"}'
```

`GET /posts/latest` (200)

```bash
curl -i http://127.0.0.1:8000/posts/latest
```

`GET /posts/{post_id}` (200)

```bash
curl -i http://127.0.0.1:8000/posts/1
```

`PUT /posts/{post_id}` (200)

```bash
curl -i -X PUT http://127.0.0.1:8000/posts/1 -H "Content-Type: application/json" -d '{"title": "Changed", "content": "Hello again", "published": false}'
```

`DELETE /posts/{post_id}` (204)

```bash
curl -i -X DELETE http://127.0.0.1:8000/posts/1
```

Errors: missing post (404)

```bash
curl -i http://127.0.0.1:8000/posts/999
```

Errors: id is not a number (422)

```bash
curl -i http://127.0.0.1:8000/posts/abc
```

Errors: missing `content` field (422)

```bash
curl -i -X POST http://127.0.0.1:8000/posts -H "Content-Type: application/json" -d '{"title": "No content"}'
```

## Be able to explain

- Path parameter vs query parameter vs request body
- Why `/posts/latest` must be declared before `/posts/{post_id}`
- What status codes 200, 201, 204, 404 and 422 mean
- Why the data disappears when the server restarts
