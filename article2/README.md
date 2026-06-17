# Article 2 — From "It Builds" to Reproducible: Tagging, Caching, and .dockerignore

📖 **Read the article:** [From "It Builds" to Reproducible Deploys](https://medium.com/data-bistrot/docker-from-it-builds-to-reproducible-deploys-d9dd4ef540a6)

Improved FastAPI application demonstrating Docker best practices: caching optimization, build arguments, tagging strategies, and .dockerignore.

## What's New vs Article 1

- **Build arguments** (`ARG`) for Python version and app version
- **Optimized Dockerfile** with better layer ordering for caching
- **HEALTHCHECK** instruction for container health monitoring
- **Enhanced `.dockerignore`** with comprehensive exclusions
- **Tagging strategy** examples (dev, semantic versioning, git-sha)

## Quick Start

### Build with default arguments

```bash
docker build -t hello-api:dev .
```

### Build with custom Python version

```bash
docker build --build-arg PYTHON_VERSION=3.11 -t hello-api:py311 .
```

### Build with version tag

```bash
docker build --build-arg APP_VERSION=1.0.0 -t hello-api:1.0.0 .
```

### Run the container

```bash
docker run --rm -p 8000:8000 hello-api:dev
```

### Test endpoints

```bash
# Root endpoint (shows version)
curl http://localhost:8000/

# Health check
curl http://localhost:8000/health

# Info endpoint (detailed)
curl http://localhost:8000/info
```

## Key Concepts Demonstrated

- **Layer caching**: dependencies before code to maximize cache reuse
- **Build arguments**: parameterize builds without hardcoding
- **Environment variables**: runtime configuration with build-time defaults
- **HEALTHCHECK**: Docker's built-in container health monitoring
- **`.dockerignore`**: prevent slow builds and accidental secret leaks