# Testing and Docker

Matches the KodeKloud **Testing** section (first lessons) and the **Docker** lesson. The app under test and in the container is the one from `04_advanced_fastapi`.

All commands run from the repo root.

## Part 1: pytest basics

`test_basics.py` shows plain asserts, `parametrize`, a fixture and `pytest.raises`.

```bash
pytest 06_testing_docker/test_basics.py -x
```

## Part 2: test your API

The fixtures are in `conftest.py`, the tests in `test_api.py`. They use in-memory SQLite, so no PostgreSQL is needed.

```bash
pytest 06_testing_docker -v
```

A test that cannot fail proves nothing. Break something in the stage 04 app on purpose, watch a test fail, then undo it.

## Part 3: one container

The `Dockerfile` explains each step in its comments. Start Docker first (`colima start` if you use Colima). `.dockerignore` at the repo root keeps `.env` and other files out of the image.

```bash
docker build -f 06_testing_docker/Dockerfile -t posts-api .
```

Run it with a throwaway SQLite database and a throwaway secret:

```bash
docker run --rm --name posts-api -p 127.0.0.1:8005:8000 -e SECRET_KEY=$(openssl rand -hex 32) -e DATABASE_URL=sqlite:////tmp/app.db posts-api
```

Open http://127.0.0.1:8005/docs. Press `Ctrl+C` to stop.

## Part 4 (optional): API and PostgreSQL together (Compose)

Not run or verified in this repo.

The image holds only the app. Compose starts it next to a separate `postgres:17` container; the API reaches it by the service name `db`, and a volume keeps the data.

Docker Desktop includes `docker compose`. With Colima and Homebrew, install the `docker-compose` command once:

```bash
brew install docker-compose
```

Create your local settings (git-ignored) and fill both values with `openssl rand -hex 32`:

```bash
cp 06_testing_docker/.env.example 06_testing_docker/.env
```

```bash
docker-compose -f 06_testing_docker/compose.yaml up --build
```

Stop and keep the data:

```bash
docker-compose -f 06_testing_docker/compose.yaml down
```

## Be able to explain

- What a fixture is, and why each test gets a fresh database
- What `dependency_overrides` does
- Image vs container
- Why `requirements.txt` is copied before the code in a Dockerfile
- Why secrets are passed at run time and never built into the image
