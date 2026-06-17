# Article 1 — Docker Hello World: Building, Running, and Debugging

📖 **Read the article:** [Docker Hello World: Building, Running, and Debugging](https://medium.com/data-bistrot/docker-hello-world-building-running-and-debugging-bb211b5e9b85)

Minimal FastAPI application demonstrating Docker's mental model: images, containers, and layers.

## Prerequisites

- Docker installed (Docker Desktop or Docker Engine)
- No Python installation required on your host machine (Docker handles it)

## Quick Start

### 1. Build the image

```bash
docker build -t hello-api:dev .
```

### 2. Run the container

```bash
docker run -d -p 8000:8000 --name hello-api-1 hello-api:dev
```

### 3. Test the API

```bash
# Root endpoint
curl http://localhost:8000

# Health check
curl http://localhost:8000/health
```

### 4. View logs

```bash
docker logs hello-api-1
```

### 5. Clean up

```bash
docker stop hello-api-1
docker rm hello-api-1
```

## What You'll Learn

- Images vs containers (blueprint vs runtime)
- Docker layer caching
- Container lifecycle: build → run → logs → exec → stop → rm
- Logging to stdout as the Docker contract