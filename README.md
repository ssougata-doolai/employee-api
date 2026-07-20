# Employee API - FastAPI + Docker + CI/CD + AWS

## Project Overview

This project was built to gain hands-on experience with:

- Git
- GitHub
- Docker
- Docker Compose
- FastAPI
- PostgreSQL
- GitHub Actions
- GitHub Container Registry (GHCR)
- AWS EC2
- CI/CD Pipeline

The application itself is intentionally simple. The focus of this repository is learning modern DevOps practices.

---

# Tech Stack

- FastAPI
- PostgreSQL
- Docker
- Docker Compose
- UV Package Manager
- Pytest
- Ruff
- GitHub Actions
- GitHub Container Registry
- AWS EC2

---

# Project Structure

```
employee-api/
│
├── app/
│   ├── api/
│   ├── schemas/
│   ├── services/
│   └── main.py
│
├── tests/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── uv.lock
└── README.md
```

---

# Local Setup

## Clone Repository

```bash
git clone <repository-url>
cd employee-api
```

## Create Virtual Environment

```bash
uv sync
```

## Run Application

```bash
uv run uvicorn app.main:app --reload
```

Application:

```
http://127.0.0.1:8000
```

Health endpoint:

```
http://127.0.0.1:8000/health
```

---

# Docker

Build

```bash
docker compose build
```

Start

```bash
docker compose up -d
```

Stop

```bash
docker compose down
```

View Logs

```bash
docker logs employee-api
```

---

# PostgreSQL

Start

```bash
docker compose up postgres -d
```

Connect

```bash
docker exec -it employee-db psql -U <username>
```

---

# Testing

Run Ruff

```bash
uv run ruff check .
```

Auto Fix

```bash
uv run ruff check . --fix
```

Run Tests

```bash
uv run pytest
```

Run Pre-commit

```bash
uv run pre-commit run --all-files
```

---

# Git Workflow

Create Feature Branch

```bash
git checkout -b feature/<feature-name>
```

Commit

```bash
git add .
git commit -m "<message>"
```

Push

```bash
git push -u origin feature/<feature-name>
```

Create Pull Request

Merge to main after CI passes.

---

# CI Pipeline

Feature Branch

- Ruff
- Pytest
- Build Docker Image

Main Branch

- Ruff
- Pytest
- Build Docker Image
- Push Docker Image to GHCR

---

# Docker Image

Repository

```
ghcr.io/<github-username>/employee-api
```

Tags

```
latest
```

Future tags

```
v1.0.0
commit-sha
```

---

# Future Improvements

- Multi-stage Docker Build
- Docker Image Versioning
- AWS EC2 Deployment
- Automatic CD
- Nginx Reverse Proxy
- HTTPS
- Monitoring
- Logging