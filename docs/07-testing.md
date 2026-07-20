# docs/07-testing.md

# Testing & Code Quality

---

# Introduction

Writing code is only one part of software development.

An equally important part is ensuring that the code works correctly today and continues to work after future changes.

Testing provides confidence that the application behaves as expected.

In this project, testing is integrated into both the local development workflow and the Continuous Integration (CI) pipeline.

---

# Why Testing?

Imagine the following scenario.

```
Developer

↓

Adds New Feature

↓

Accidentally Breaks Existing API

↓

Pushes Code

↓

Production Failure
```

Without testing, bugs are often discovered by users.

With automated testing:

```
Developer

↓

Write Code

↓

Run Tests

↓

Bug Detected

↓

Fix

↓

Deploy
```

Problems are detected before deployment.

---

# What is Automated Testing?

Automated testing means writing code that verifies other code.

Instead of manually checking every endpoint after each change, test scripts execute automatically.

Example:

```
Application

↓

Run Test

↓

Expected Response?

↓

Pass / Fail
```

---

# Types of Testing

Software testing is generally divided into several categories.

---

## Unit Testing

Tests a single function or component.

Example

```
Employee Validation

↓

Correct Input?

↓

Correct Output?
```

No database or external services are involved.

Unit tests are:

- Fast
- Simple
- Easy to maintain

---

## Integration Testing

Tests interactions between multiple components.

Example

```
FastAPI

↓

PostgreSQL

↓

Response
```

Integration tests verify that the complete system works together.

---

## End-to-End Testing

Simulates real user behavior.

Example

```
Browser

↓

Login

↓

Create Employee

↓

Update Employee

↓

Delete Employee
```

This provides the highest confidence but is usually slower.

---

# Testing Pyramid

A common testing strategy is the Testing Pyramid.

```
            End-to-End
                ▲
                │
         Integration Tests
                ▲
                │
          Unit Tests
```

The majority of tests should be unit tests because they are faster and easier to execute.

---

# Pytest

Our project uses **Pytest**.

Pytest is the most popular testing framework for Python.

Advantages:

- Easy syntax
- Powerful assertions
- Rich plugin ecosystem
- Automatic test discovery

---

# Project Structure

```
tests/

├── test_health.py
```

Every file beginning with

```
test_
```

is automatically discovered by Pytest.

---

# Writing a Test

Example

```python
def test_health():
    response = client.get("/health")

    assert response.status_code == 200
```

Explanation

```
Send Request

↓

Receive Response

↓

Compare Result

↓

Pass / Fail
```

---

# Assertions

Assertions verify expected behavior.

Example

```python
assert response.status_code == 200
```

If the condition is false,

Pytest reports a failure.

---

# Running Tests

```bash
uv run pytest
```

Pytest automatically searches for tests inside the

```
tests/
```

directory.

---

# Test Output

Successful execution

```
1 passed
```

Failure

```
FAILED

AssertionError
```

---

# Why Test the Health Endpoint?

Our project currently contains a simple API.

Testing

```
GET /health
```

ensures

- FastAPI starts correctly
- Routing works
- CI is functioning
- Docker container is healthy

As the project grows,

additional tests will be added.

---

# Code Quality

Testing verifies behavior.

Code quality tools verify code style.

These are different responsibilities.

```
Testing

↓

Does it work?

```

```
Linting

↓

Is the code clean?
```

---

# Ruff

Ruff is an extremely fast Python linter.

It detects

- Syntax errors
- Unused imports
- Formatting problems
- Style violations

---

# Running Ruff

```bash
uv run ruff check .
```

---

# Automatically Fixing Problems

```bash
uv run ruff check . --fix
```

Many formatting issues are corrected automatically.

---

# Why Linting Matters

Suppose a developer writes

```python
import os
```

but never uses it.

The application still works.

However,

unused imports

- reduce readability
- increase maintenance cost
- indicate poor code quality

Ruff detects these issues automatically.

---

# Pre-commit Hooks

Running tests manually is easy to forget.

Pre-commit solves this problem.

Workflow

```
git commit

↓

Pre-commit

↓

Run Ruff

↓

Run Tests

↓

Commit Allowed
```

If checks fail,

the commit is rejected.

---

# Why Use Pre-commit?

Without hooks

```
Write Bad Code

↓

Commit

↓

Push

↓

CI Fails
```

With hooks

```
Write Bad Code

↓

Commit

↓

Rejected Immediately
```

Problems are fixed before reaching GitHub.

---

# CI Integration

Testing is not limited to local development.

GitHub Actions automatically executes

- Ruff
- Pytest

for every Pull Request.

Only passing code can be merged.

---

# Best Practices

- Test new features.
- Keep tests independent.
- Write meaningful assertions.
- Keep tests fast.
- Automate testing.
- Never ignore failing tests.

---

# Common Mistakes

- Skipping tests
- Writing extremely large test files
- Depending on test execution order
- Ignoring lint warnings
- Committing failing code

---

# Summary

Testing ensures software behaves correctly while linting ensures software is written cleanly.

Together with Pre-commit and GitHub Actions, they create the first layer of quality assurance before code reaches production.