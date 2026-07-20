# DevOps Cheat Sheet

---

# Git

## Initialize Repository

```bash
git init
```

## Clone Repository

```bash
git clone <repo>
```

## Status

```bash
git status
```

## Add Changes

```bash
git add .
```

## Commit

```bash
git commit -m "message"
```

## Push

```bash
git push
```

## Pull

```bash
git pull
```

## Create Branch

```bash
git checkout -b feature/docker
```

## Switch Branch

```bash
git checkout main
```

## Merge

```bash
git merge feature/docker
```

## Delete Branch

```bash
git branch -d feature/docker
```

## View History

```bash
git log --oneline --graph --all
```

---

# Linux

Current Directory

```bash
pwd
```

List Files

```bash
ls -la
```

Change Directory

```bash
cd
```

Create Folder

```bash
mkdir
```

Copy

```bash
cp
```

Move

```bash
mv
```

Remove

```bash
rm
```

Find Process

```bash
ps aux
```

Kill Process

```bash
kill -9 PID
```

---

# Docker

Build

```bash
docker build -t employee-api .
```

Run

```bash
docker run -p 8000:8000 employee-api
```

Images

```bash
docker images
```

Containers

```bash
docker ps
```

All Containers

```bash
docker ps -a
```

Logs

```bash
docker logs container
```

Shell

```bash
docker exec -it container bash
```

Remove Container

```bash
docker rm -f container
```

Remove Image

```bash
docker rmi image
```

Prune

```bash
docker system prune
```

---

# Docker Compose

Start

```bash
docker compose up -d
```

Stop

```bash
docker compose down
```

Rebuild

```bash
docker compose up --build
```

Logs

```bash
docker compose logs -f
```

Status

```bash
docker compose ps
```

Restart

```bash
docker compose restart
```

---

# uv

Install

```bash
uv sync
```

Run

```bash
uv run
```

Add Dependency

```bash
uv add package
```

Add Dev Dependency

```bash
uv add --dev package
```

---

# Ruff

Check

```bash
uv run ruff check .
```

Fix

```bash
uv run ruff check . --fix
```

Format

```bash
uv run ruff format .
```

---

# Pytest

Run Tests

```bash
uv run pytest
```

Verbose

```bash
uv run pytest -v
```

Single File

```bash
uv run pytest tests/test_health.py
```

---

# Pre-commit

Install

```bash
uv run pre-commit install
```

Run

```bash
uv run pre-commit run --all-files
```

---

# GitHub Actions

Workflow

```
.github/workflows/ci.yml
```

Triggers

```
push

pull_request

workflow_dispatch
```

---

# Docker Registry

Login

```bash
docker login ghcr.io
```

Pull

```bash
docker pull ghcr.io/<username>/employee-api:latest
```

Push

```bash
docker push ghcr.io/<username>/employee-api:latest
```

---

# PostgreSQL

Connect

```bash
docker exec -it employee-db psql -U postgres
```

List Databases

```sql
\l
```

List Tables

```sql
\dt
```

Exit

```sql
\q
```

---

# AWS EC2

SSH

```bash
ssh -i key.pem ubuntu@<ip>
```

Update

```bash
sudo apt update
sudo apt upgrade -y
```

Install Docker

```bash
sudo apt install docker.io -y
```

Enable Docker

```bash
sudo systemctl enable docker
```

Start Docker

```bash
sudo systemctl start docker
```

---

# Systemd

Status

```bash
systemctl status docker
```

Restart

```bash
sudo systemctl restart docker
```

Stop

```bash
sudo systemctl stop docker
```

---

# Useful Docker Commands

Container Resource Usage

```bash
docker stats
```

Inspect

```bash
docker inspect container
```

Image History

```bash
docker history image
```

Networks

```bash
docker network ls
```

Volumes

```bash
docker volume ls
```

---

# Complete CI/CD Flow

```
Developer

↓

Feature Branch

↓

Commit

↓

Push

↓

GitHub Actions

↓

Ruff

↓

Pytest

↓

Docker Build

↓

Pull Request

↓

Review

↓

Merge

↓

GitHub Actions

↓

Push Image

↓

GHCR

↓

AWS EC2

↓

docker pull

↓

docker compose up -d

↓

Application Running
```

---

# Ports

| Service | Port |
|----------|------|
| FastAPI | 8000 |
| PostgreSQL | 5432 |
| HTTP | 80 |
| HTTPS | 443 |
| SSH | 22 |

---

# Interview Keywords

- CI
- CD
- Docker
- Container
- Image
- Layer
- Registry
- GitHub Actions
- Runner
- Workflow
- Job
- Step
- Artifact
- Cache
- Volume
- Network
- FastAPI
- PostgreSQL
- EC2
- GHCR
- Health Check
- Observability