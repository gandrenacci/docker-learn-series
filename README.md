# Docker for AI Practitioners — Code Examples

This repository contains the runnable code examples from the **Docker for AI Practitioners** series on [Data Bistrot](https://medium.com/data-bistrot).

## Articles

| # | Article | Code |
|---|---------|------|
| 1 | [Docker Hello World: Building, Running, and Debugging](https://medium.com/data-bistrot/docker-hello-world-building-running-and-debugging-bb211b5e9b85) | [`article1/`](./article1) |
| 2 | [From "It Builds" to Reproducible: Tagging, Caching, and .dockerignore](https://medium.com/data-bistrot/docker-from-it-builds-to-reproducible-deploys-d9dd4ef540a6) | [`article2/`](./article2) |

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) installed on your machine
- No Python installation required — Docker handles it

## How to Use

Each article folder is self-contained. Navigate to the folder and follow its README:

```bash
cd article1
docker build -t hello-api:dev .
docker run -d -p 8000:8000 --name hello-api-1 hello-api:dev
curl http://localhost:8000
```

## Project Structure

```
docker-learn-series/
├── README.md              # ← You are here
├── article1/              # Minimal FastAPI + first Dockerfile
│   ├── Dockerfile
│   ├── main.py
│   ├── requirements.txt
│   ├── .dockerignore
│   └── README.md
└── article2/              # Optimized Dockerfile + build args
    ├── Dockerfile
    ├── main.py
    ├── requirements.txt
    ├── .dockerignore
    └── README.md
```

## License

MIT