# docs/05-docker-compose.md

# Docker Compose

---

# What is Docker Compose?

Docker Compose is a tool that allows multiple Docker containers to be managed together using a single YAML configuration file.

Instead of manually starting multiple containers using several `docker run` commands, Docker Compose allows us to describe the complete application stack in one file.

For our project, Docker Compose starts:

- FastAPI Application
- PostgreSQL Database

with a single command.

---

# Why Do We Need Docker Compose?

Imagine starting every service manually.

```
docker run postgres ...

↓

Wait

↓

docker run employee-api ...

↓

Connect network

↓

Create volume

↓

Pass environment variables
```

As the application grows, this becomes difficult to maintain.

Docker Compose simplifies everything.

```
docker compose up
```

Everything starts automatically.

---

# Single Container vs Multi-Container

Before Docker Compose

```
FastAPI
```

After Docker Compose

```
             Docker Compose

                   │

        ┌──────────┴──────────┐

        │                     │

   FastAPI Container    PostgreSQL Container

        │                     │

        └──────────┬──────────┘

                   │

           Docker Network

                   │

             Named Volume
```

---

# docker-compose.yml

Docker Compose reads configuration from

```
docker-compose.yml
```

This file describes the complete application.

Example

```yaml
services:

  app:

  postgres:

volumes:

networks:
```

Everything required to run the application is defined here.

---

# Compose File Structure

```
version (optional)

↓

services

↓

volumes

↓

networks
```

Modern versions no longer require the `version` field.

---

# Services

A service represents one container.

Example

```yaml
services:

  app:

  postgres:
```

Each service becomes an independent Docker container.

---

# Our Services

Our project contains two services.

```
app

↓

Runs FastAPI
```

```
postgres

↓

Runs PostgreSQL
```

Docker Compose automatically starts both.

---

# Image vs Build

A service can either

Build an image

```yaml
build: .
```

or

Download an image

```yaml
image: postgres:17
```

Our project uses both.

```
FastAPI

↓

Build locally
```

```
PostgreSQL

↓

Download official image
```

---

# Ports

Ports expose services to the host machine.

Example

```yaml
ports:

- "8000:8000"
```

Meaning

```
Host

8000

↓

Container

8000
```

---

# Environment Variables

Applications often require configuration.

Instead of hardcoding values

```
Database Password

Database Username

Database Name
```

we use environment variables.

Example

```yaml
environment:

POSTGRES_USER=user

POSTGRES_PASSWORD=password
```

---

# env_file

Instead of writing secrets inside Compose,

we store them inside

```
.env
```

Compose loads them using

```yaml
env_file:

- .env
```

Advantages

- Cleaner configuration
- Better security
- Easier deployment

---

# depends_on

Some services depend on others.

FastAPI requires PostgreSQL.

Example

```yaml
depends_on:

- postgres
```

This tells Docker Compose

```
Start PostgreSQL

↓

Then Start FastAPI
```

Note:

It guarantees startup order,

not database readiness.

---

# Docker Networks

Compose automatically creates a private network.

```
FastAPI

↓

employee-api_default

↓

PostgreSQL
```

Every service communicates using service names.

Instead of

```
192.168.0.10
```

we simply use

```
postgres
```

inside the application.

---

# Service Discovery

This is one of Docker Compose's biggest advantages.

Example

```
postgres

↓

DNS Resolution

↓

Container IP
```

Docker automatically resolves

```
postgres
```

to the correct container.

No IP configuration is required.

---

# Volumes

Containers are temporary.

Databases are not.

Compose creates persistent storage using volumes.

Example

```yaml
volumes:

postgres_data:
```

Now

```
Delete Container

↓

Volume Still Exists

↓

Data Preserved
```

---

# Starting Containers

Start

```bash
docker compose up
```

Detached mode

```bash
docker compose up -d
```

Detached mode keeps containers running in the background.

---

# Stopping Containers

```bash
docker compose down
```

Stops and removes containers.

Volumes remain unless explicitly removed.

---

# Rebuilding

After changing source code

```bash
docker compose up --build
```

Docker rebuilds the image before starting containers.

---

# Viewing Logs

Entire application

```bash
docker compose logs
```

Live logs

```bash
docker compose logs -f
```

Single service

```bash
docker compose logs app
```

---

# Viewing Running Services

```bash
docker compose ps
```

Shows

- Running containers
- Ports
- Status

---

# Scaling Services

Compose can start multiple instances.

Example

```bash
docker compose up --scale app=3
```

Three FastAPI containers are created.

This is useful for load balancing.

---

# Advantages

- Single configuration file
- Easy networking
- Automatic DNS
- Persistent volumes
- Easy scaling
- One-command deployment
- Better development workflow

---

# Best Practices

- Keep one service per container.
- Use environment variables.
- Never hardcode secrets.
- Use named volumes for databases.
- Keep Compose files readable.
- Use service names instead of IP addresses.

---

# Common Mistakes

- Forgetting volumes
- Hardcoding passwords
- Using localhost instead of service names
- Forgetting depends_on
- Exposing unnecessary ports

---

# Summary

Docker Compose simplifies multi-container applications by defining infrastructure as code. Instead of manually creating networks, volumes, and containers, everything is described in a single YAML file, making the development environment reproducible and easy to manage.