# docs/04-docker.md

# Docker

---

# What is Docker?

Docker is a containerization platform that allows applications to run consistently across different environments.

It packages an application together with:

- Source Code
- Dependencies
- Runtime
- Libraries
- Configuration

into a single unit called a **Container**.

This eliminates the classic problem:

> "It works on my machine."

---

# Why Do We Need Docker?

Imagine a Python project.

It requires

```
Python 3.13

FastAPI

uv

PostgreSQL Driver

Specific Libraries
```

Developer A installs everything.

Developer B has Python 3.11.

The application breaks.

Docker solves this by packaging everything together.

```
Laptop

↓

Docker Image

↓

Runs Anywhere
```

---

# Virtual Machines vs Containers

Virtual Machine

```
Hardware

↓

Host OS

↓

Hypervisor

↓

Guest OS

↓

Application
```

Container

```
Hardware

↓

Host OS

↓

Docker Engine

↓

Container

↓

Application
```

Containers share the host operating system.

Therefore they are

- Faster
- Smaller
- Lightweight

---

# Docker Architecture

Docker consists of three major components.

```
Docker Client

↓

Docker Daemon

↓

Docker Registry
```

---

## Docker Client

Commands you type.

Example

```bash
docker build
docker run
docker ps
```

---

## Docker Daemon

Runs in the background.

Responsible for

- Building images
- Starting containers
- Managing networks
- Managing volumes

---

## Docker Registry

Stores Docker images.

Examples

- Docker Hub
- GitHub Container Registry (GHCR)
- Amazon ECR

---

# Docker Image

A Docker Image is an immutable blueprint.

Think of it like a class in OOP.

```
Image

↓

Create

↓

Container
```

Images never change.

Whenever something changes, Docker creates a new image.

---

# Docker Container

A running instance of an image.

Like

```
Python Class

↓

Object
```

```
Docker Image

↓

Container
```

Multiple containers can run from the same image.

---

# Dockerfile

A Dockerfile contains instructions for building an image.

Example

```dockerfile
FROM python:3.13-slim

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN pip install uv

RUN uv sync --frozen

COPY . .

EXPOSE 8000

CMD ["uv","run","uvicorn","app.main:app","--host","0.0.0.0","--port","8000"]
```

Each instruction creates a Docker layer.

---

# Docker Layers

Docker builds images layer by layer.

```
Base Image

↓

Install uv

↓

Install Dependencies

↓

Copy Source Code

↓

Run Application
```

Layers are cached.

If only the source code changes

Docker reuses previous layers.

This makes builds much faster.

---

# Common Dockerfile Instructions

## FROM

Specifies the base image.

```dockerfile
FROM python:3.13-slim
```

---

## WORKDIR

Sets the working directory.

```dockerfile
WORKDIR /app
```

Equivalent to

```bash
cd /app
```

---

## COPY

Copies files from your computer into the image.

```dockerfile
COPY . .
```

---

## RUN

Executes commands during image creation.

Example

```dockerfile
RUN uv sync
```

Runs only while building.

---

## CMD

Specifies the default command executed when a container starts.

Example

```dockerfile
CMD ["uv","run","uvicorn","app.main:app"]
```

---

## EXPOSE

Documents which port the application uses.

```
EXPOSE 8000
```

---

## HEALTHCHECK

Allows Docker to verify whether the application is healthy.

Example

```dockerfile
HEALTHCHECK CMD curl http://localhost:8000/health
```

If the endpoint fails repeatedly,

Docker marks the container as

```
Unhealthy
```

---

# Building Images

```bash
docker build -t employee-api .
```

Explanation

```
-t
```

Tag

```
employee-api
```

Image name

```
.
```

Current directory.

---

# Running Containers

```bash
docker run -p 8000:8000 employee-api
```

Meaning

```
Host Port

↓

8000

↓

Container Port

↓

8000
```

---

# Viewing Containers

Running

```bash
docker ps
```

All

```bash
docker ps -a
```

---

# Viewing Images

```bash
docker images
```

---

# Viewing Logs

```bash
docker logs <container-name>
```

Essential for debugging production deployments.

---

# Entering a Container

```bash
docker exec -it <container-name> bash
```

Useful for

- Debugging
- Checking files
- Running commands

---

# Removing Containers

```bash
docker rm container-name
```

Force remove

```bash
docker rm -f container-name
```

---

# Removing Images

```bash
docker rmi employee-api
```

---

# Docker Networking

Containers communicate through virtual networks.

Example

```
FastAPI

↓

Docker Network

↓

PostgreSQL
```

Instead of using IP addresses,

containers communicate using service names.

```
postgres
```

instead of

```
192.168.x.x
```

---

# Docker Volumes

Containers are temporary.

Data inside them disappears after deletion.

Volumes provide persistent storage.

```
Container

↓

Volume

↓

Disk
```

Our PostgreSQL database uses a named volume.

---

# Image Lifecycle

```
Dockerfile

↓

docker build

↓

Image

↓

docker run

↓

Container

↓

docker stop

↓

docker rm
```

---

# Best Practices

- Use small base images.
- Minimize image layers.
- Keep images immutable.
- Ignore unnecessary files with `.dockerignore`.
- Use environment variables.
- Do not store secrets inside images.

---

# Common Mistakes

- Copying unnecessary files
- Forgetting `.dockerignore`
- Using `latest` blindly
- Running everything as root
- Hardcoding credentials
- Huge image sizes

---

# Summary

Docker provides a reproducible environment for running applications. By packaging the application and its dependencies into portable containers, Docker eliminates environment inconsistencies and becomes the foundation for modern CI/CD pipelines and cloud-native deployments.