# Project Architecture

This document illustrates how the project architecture evolved from a simple local application into a complete cloud-based CI/CD deployment.

---

# Phase 1 — Local Development

Initially, the application was simply a FastAPI application running on the local machine.

```

```
                Developer

                     │

                     ▼

              FastAPI Application

                     │

                     ▼

                Local Browser
```

Characteristics

- No Docker
- No Database
- No CI/CD
- Runs only on developer machine

---

# Phase 2 — Docker Container

The application was containerized.

```

```
             Developer

                  │

          docker build

                  │

                  ▼

           Docker Image

                  │

          docker run

                  │

                  ▼

          Docker Container

                  │

                  ▼

            FastAPI API
```

Advantages

- Consistent environment
- Portable
- Same image everywhere

---

# Phase 3 — Multi-container Application

Docker Compose introduced PostgreSQL.

```

```
             Docker Compose

                    │

      ┌─────────────┴──────────────┐

      │                            │

      ▼                            ▼

FastAPI Container         PostgreSQL Container

      │                            │

      └─────────────┬──────────────┘

                    │

              Docker Network

                    │

             Persistent Volume
```

Advantages

- Service discovery
- Persistent data
- Easy startup

---

# Phase 4 — Git Workflow

Development became collaborative.

```

```
Developer

↓

Feature Branch

↓

Commit

↓

Push

↓

Pull Request

↓

Review

↓

Merge

↓

main
```

Advantages

- Code review
- Safe collaboration
- Protected main branch

---

# Phase 5 — Continuous Integration

GitHub Actions automatically validates every change.

```

```
Developer

↓

Push

↓

GitHub Actions

↓

Checkout

↓

Install Dependencies

↓

Run Ruff

↓

Run Pytest

↓

Build Docker Image
```

Advantages

- Automatic validation
- Early bug detection
- Repeatable builds

---

# Phase 6 — Container Registry

Images are now stored centrally.

```

```
GitHub Actions

↓

Docker Build

↓

Docker Image

↓

GHCR

↓

Image Repository
```

Advantages

- Centralized images
- Version history
- Easy deployment

---

# Phase 7 — Cloud Deployment

Applications move from local machine to cloud.

```

```
                 Internet

                     │

                     ▼

               AWS EC2 Server

                     │

              Docker Engine

                     │

             Docker Container

                     │

                 FastAPI API
```

Advantages

- Public accessibility
- Cloud infrastructure
- Production environment

---

# Phase 8 — Complete CI/CD Pipeline

```

```
                Developer

                     │

                     ▼

             Feature Branch

                     │

                     ▼

                 GitHub

                     │

              Pull Request

                     │

                     ▼

             GitHub Actions

          ┌──────────┴──────────┐

          │                     │

      Ruff                 Pytest

          │                     │

          └──────────┬──────────┘

                     │

              Docker Build

                     │

                     ▼

                    GHCR

                     │

             docker pull

                     │

                     ▼

                 AWS EC2

                     │

            Docker Compose

                     │

                     ▼

               FastAPI API

                     │

                     ▼

                  Internet
```

---

# Future Architecture

Future improvements

```

```
                    Users

                      │

                      ▼

                   Cloudflare

                      │

                      ▼

                    Nginx

                      │

          ┌───────────┴───────────┐

          │                       │

          ▼                       ▼

      FastAPI               FastAPI

          │                       │

          └───────────┬───────────┘

                      │

                  PostgreSQL

                      │

             Automated Backup
```

Future additions

- HTTPS
- Load Balancer
- Multiple Containers
- Auto Scaling
- Monitoring
- Logging
- Kubernetes

---

# Technology Flow

```
Git

↓

GitHub

↓

GitHub Actions

↓

Docker

↓

GHCR

↓

AWS EC2

↓

Docker Compose

↓

FastAPI

↓

PostgreSQL

↓

Users
```

---

# Learning Journey

```
FastAPI

↓

Docker

↓

Docker Compose

↓

Git

↓

GitHub

↓

Testing

↓

GitHub Actions

↓

GHCR

↓

AWS EC2

↓

Continuous Deployment

↓

Monitoring
```

This repository documents the complete journey from local development to cloud deployment using modern DevOps practices.