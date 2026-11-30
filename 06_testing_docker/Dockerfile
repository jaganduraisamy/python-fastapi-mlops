# Build from the repo root: docker build -f 06_testing_docker/Dockerfile -t posts-api .

# small official Python image
FROM python:3.12-slim

# later commands run in /app
WORKDIR /app

# dependencies first: this layer is reused until requirements.txt changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# application code from stage 04
COPY 04_advanced_fastapi .

# do not run the server as root
RUN useradd --no-create-home app
USER app

# documents the port; publish it with -p
EXPOSE 8000

# 0.0.0.0 so the server is reachable from outside the container
CMD ["fastapi", "run", "main.py", "--host", "0.0.0.0", "--port", "8000"]
