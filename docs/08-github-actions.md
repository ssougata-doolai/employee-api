# docs/08-github-actions.md

# GitHub Actions (Continuous Integration)

---

# Introduction

Modern software development rarely relies on manual testing or deployment.

Instead, every code change automatically triggers a series of checks.

This automation is known as **Continuous Integration (CI).**

GitHub Actions is GitHub's built-in automation platform for implementing CI/CD pipelines.

---

# What is Continuous Integration?

Continuous Integration (CI) is the practice of automatically building, testing, and validating code whenever developers push changes to a repository.

Instead of waiting until deployment to discover problems, CI detects issues immediately.

Workflow

```
Developer

↓

Push

↓

CI

↓

Tests

↓

Success / Failure
```

---

# Why Do We Need CI?

Without CI

```
Developer A

↓

Pushes Code

↓

Developer B

↓

Pulls Code

↓

Application Broken
```

Nobody notices until much later.

With CI

```
Push

↓

Automatic Testing

↓

Problem Found

↓

Merge Blocked
```

Poor-quality code never reaches the main branch.

---

# Why GitHub Actions?

Before GitHub Actions,

developers commonly used

- Jenkins
- Travis CI
- CircleCI

GitHub Actions integrates directly with GitHub.

Advantages

- Free for public repositories
- Integrated with GitHub
- Easy configuration
- Marketplace Actions
- Supports Linux, Windows, macOS

---

# GitHub Actions Architecture

```
Repository

↓

Workflow

↓

Jobs

↓

Steps

↓

Commands
```

Each level performs a different responsibility.

---

# Workflow

A workflow is a YAML file.

Example

```
.github/workflows/ci.yml
```

It defines

- When automation runs
- What automation performs

---

# Trigger

Every workflow starts with an event.

Examples

```
Push

Pull Request

Release

Manual Trigger

Schedule
```

Our project uses

```
push

pull_request
```

---

# Workflow Structure

```yaml
name:

on:

jobs:
```

These are the three main sections.

---

# Jobs

A workflow may contain multiple jobs.

Example

```
CI

↓

Build

↓

Deploy
```

Jobs can run

- sequentially
- in parallel

---

# Steps

Each job contains multiple steps.

Example

```
Checkout

↓

Setup Python

↓

Install uv

↓

Run Ruff

↓

Run Tests

↓

Build Docker Image
```

---

# Runner

Jobs execute on machines called runners.

Example

```yaml
runs-on: ubuntu-latest
```

GitHub creates a temporary Linux VM.

After execution,

the machine is destroyed.

---

# Actions

An Action is a reusable automation component.

Example

```yaml
uses: actions/checkout@v4
```

Instead of writing

```
git clone
```

ourselves,

GitHub provides a reusable action.

---

# Our Workflow

Current pipeline

```
Feature Branch

↓

Push

↓

GitHub Actions

↓

Checkout Repository

↓

Setup Python

↓

Install uv

↓

Install Dependencies

↓

Run Ruff

↓

Run Pytest

↓

Build Docker Image

↓

Success
```

For

```
main
```

an additional step executes

```
Login GHCR

↓

Push Docker Image
```

---

# Why Don't We Push Images From Feature Branches?

Initially,

our workflow pushed images after every branch update.

We changed this.

New workflow

```
Feature Branch

↓

Build Only

↓

Pull Request

↓

Build Only

↓

Merge

↓

Push Image
```

Reason

Only reviewed and approved code should produce deployable artifacts.

---

# Conditional Execution

GitHub Actions supports conditions.

Example

```yaml
if: github.ref == 'refs/heads/main'
```

Meaning

Only execute this step

when running on

```
main
```

---

# Environment Variables

Example

```yaml
env:

PYTHON_VERSION: "3.13"
```

Avoid repeating values multiple times.

---

# Secrets

Sensitive information should never appear inside workflows.

GitHub provides encrypted secrets.

Example

```
GITHUB_TOKEN

AWS_ACCESS_KEY

AWS_SECRET_KEY
```

---

# Artifacts

Workflows can store generated files.

Examples

- Test Reports
- Coverage Reports
- Build Logs

Artifacts remain available after the workflow finishes.

---

# Caching

Downloading dependencies every run wastes time.

GitHub Actions supports caching.

Example

```
Python Packages

↓

Cache

↓

Reuse

↓

Faster CI
```

---

# Matrix Builds

Sometimes applications support multiple versions.

Matrix builds automatically test

```
Python 3.11

Python 3.12

Python 3.13
```

using one workflow.

---

# Workflow Status

GitHub displays

✅ Success

❌ Failure

for every commit and Pull Request.

Developers immediately know whether the code is safe to merge.

---

# Best Practices

- Keep workflows simple.
- Fail fast.
- Test every Pull Request.
- Store secrets securely.
- Separate CI and CD.
- Build once, deploy many.

---

# Common Mistakes

- Hardcoding credentials
- Skipping Pull Request checks
- Running unnecessary jobs
- Huge workflows
- Ignoring failed pipelines

---

# Summary

GitHub Actions automates software validation by executing tests, linting, and Docker builds whenever code changes. It forms the backbone of Continuous Integration and ensures that only verified code reaches the deployment stage.

In this project, GitHub Actions validates every Pull Request and publishes Docker images only after approved code is merged into the `main` branch, establishing a professional CI workflow similar to those used in production environments.