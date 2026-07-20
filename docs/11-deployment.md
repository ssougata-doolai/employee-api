# docs/11-deployment.md

# Deployment

---

# Introduction

Building software is only half the journey.

The final objective is to make the application available to users.

This process is called **Deployment**.

Deployment involves taking an application from the development environment and making it available in a production environment.

In this project, deployment consists of:

- Building Docker Image
- Publishing Image to GHCR
- Pulling Image on AWS EC2
- Running Docker Container
- Verifying Application Health

---

# What is Deployment?

Deployment is the process of moving software from development into an environment where users can access it.

```
Developer

↓

GitHub

↓

Docker Image

↓

Server

↓

Users
```

---

# Deployment Lifecycle

Every deployment follows a lifecycle.

```
Write Code

↓

Commit

↓

Push

↓

CI Pipeline

↓

Docker Image

↓

Registry

↓

Deployment

↓

Application Running
```

Each stage adds confidence that the software is ready.

---

# Manual Deployment

Initially, deployments are performed manually.

Example

```
SSH into Server

↓

docker pull

↓

docker stop

↓

docker rm

↓

docker run
```

Although simple,

manual deployment becomes difficult as applications grow.

Problems include

- Human error
- Slow deployments
- Inconsistent environments

---

# Continuous Deployment

Continuous Deployment (CD) automates the deployment process.

Instead of logging into the server manually,

GitHub Actions performs the deployment automatically.

Workflow

```
Merge into main

↓

GitHub Actions

↓

SSH into Server

↓

docker pull

↓

Restart Container

↓

Deployment Complete
```

---

# Difference Between CI and CD

Continuous Integration

```
Build

↓

Test

↓

Validate
```

Continuous Deployment

```
Deploy

↓

Run

↓

Production
```

CI ensures code quality.

CD ensures software reaches users.

---

# Our Deployment Architecture

```
Developer

↓

GitHub

↓

GitHub Actions

↓

Docker Build

↓

GHCR

↓

AWS EC2

↓

Docker Compose

↓

FastAPI

↓

Users
```

---

# Deploying the Docker Image

The server executes

```bash
docker pull ghcr.io/<username>/employee-api:latest
```

The newest application version is downloaded.

---

# Replacing Running Containers

Old deployment

```
Version 1

↓

Running
```

Deploy new version

```
Stop Container

↓

Remove Container

↓

Run New Container
```

The old image remains available for rollback.

---

# Rollback

Suppose Version 2 contains a bug.

Rollback simply starts the previous image.

```
Version 2

↓

Bug

↓

Run Version 1

↓

Recovered
```

This is one of Docker's biggest advantages.

---

# Deployment Strategies

There are several deployment strategies.

---

## Recreate

```
Stop Old

↓

Start New
```

Advantages

- Simple

Disadvantages

- Downtime

---

## Rolling Deployment

```
Container 1

↓

Update

↓

Container 2

↓

Update

↓

Container 3
```

Advantages

- Minimal downtime

---

## Blue-Green Deployment

```
Blue Environment

↓

Current Users
```

New version

```
Green Environment

↓

Testing

↓

Switch Traffic
```

Advantages

- Instant rollback

---

## Canary Deployment

```
New Version

↓

10% Users

↓

50%

↓

100%
```

Problems are detected before affecting everyone.

---

# Zero Downtime Deployment

Goal

```
Old Application

↓

New Application

↓

Users Never Notice
```

Achieved using

- Load Balancers
- Rolling Updates
- Blue-Green Deployment

---

# Docker Compose Deployment

Instead of individual commands

```bash
docker compose pull

docker compose up -d
```

Compose updates services automatically.

---

# Deployment Verification

Always verify

- Application starts
- Database connects
- Health endpoint responds

Example

```
GET /health

↓

200 OK
```

---

# Health Checks

Docker continuously checks

```
/health
```

If unhealthy,

Docker reports

```
UNHEALTHY
```

Future orchestrators like Kubernetes can restart unhealthy containers automatically.

---

# Production Checklist

Before deployment

✔ Tests Passed

✔ Ruff Passed

✔ Docker Image Built

✔ Image Published

✔ Server Reachable

✔ Secrets Configured

✔ Database Running

✔ Health Endpoint Working

---

# Best Practices

- Automate deployments.
- Never deploy directly from laptops.
- Keep deployments reproducible.
- Tag releases.
- Keep rollback simple.
- Verify deployments immediately.

---

# Common Mistakes

- Deploying untested code
- Manual configuration changes
- No rollback strategy
- Missing health checks
- Using latest blindly

---

# Future Improvements

Future versions of this project will include

- Automatic CD
- Nginx
- HTTPS
- Domain Name
- Blue-Green Deployment
- Kubernetes

---

# Summary

Deployment transforms validated source code into a running application. By combining Docker, GitHub Actions, GHCR, and AWS EC2, this project demonstrates a modern deployment workflow that closely resembles production DevOps environments.