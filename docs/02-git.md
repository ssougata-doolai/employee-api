# Git

---

# What is Git?

Git is a **Distributed Version Control System (DVCS)** used to track changes in source code.

Unlike traditional backup systems, Git stores the complete history of every change made to the project.

Every developer has a complete copy of the repository, including the entire commit history.

---

# Why Do We Need Git?

Imagine three developers working on the same project.

Without Git:

```

Developer A

↓

Edits file

↓

Emails ZIP

↓

Developer B overwrites changes

↓

Project breaks

```

With Git:

```

Developer A

↓

Commit

↓

Push

↓

Developer B Pulls

↓

Merge

↓

No work lost

```

Git enables collaboration while maintaining project history.

---

# Git Architecture

Git consists of three main areas.

```

Working Directory

↓

Staging Area

↓

Repository

```

---

## Working Directory

The working directory contains your project files.

This is where you write code.

```

app/

tests/

Dockerfile

README.md

```

Git does not automatically track these changes.

---

## Staging Area

The staging area acts as a temporary storage before creating a commit.

```

git add app/main.py

```

Now Git knows that this file should be included in the next commit.

---

## Repository

The repository stores permanent snapshots called commits.

```

git commit -m "Add health endpoint"

```

Now the changes become part of the project's history.

---

# Git Workflow

The standard Git workflow is:

```

Modify Files

↓

git status

↓

git add

↓

git commit

↓

git push

```

---

# Git Branches

A branch represents an independent line of development.

Instead of modifying the main branch directly, developers create feature branches.

Example:

```

main

│

├──────────── feature/docker

│

├──────────── feature/testing

│

└──────────── feature/aws

```

Each branch contains isolated changes.

---

# Why Use Feature Branches?

Suppose a developer introduces a bug.

Without feature branches:

```

main

↓

Broken Code

↓

Production Failure

```

With feature branches:

```

feature/login

↓

Testing

↓

Pull Request

↓

Review

↓

Merge

↓

main

```

Broken code never reaches production.

---

# Common Git Commands

## Initialize Repository

```bash
git init
```

Creates a new Git repository.

---

## Clone Repository

```bash
git clone <repository-url>
```

Downloads an existing repository.

---

## Check Status

```bash
git status
```

Shows:

- Modified files
- Staged files
- Untracked files

---

## Stage Files

Single file

```bash
git add app/main.py
```

All files

```bash
git add .
```

---

## Commit

```bash
git commit -m "Add employee schema"
```

Creates a snapshot of staged files.

---

## Push

```bash
git push origin feature/docker
```

Uploads commits to GitHub.

---

## Pull

```bash
git pull origin main
```

Downloads latest changes.

---

## Branches

Create

```bash
git checkout -b feature/docker
```

Switch

```bash
git checkout main
```

List

```bash
git branch
```

Delete

```bash
git branch -d feature/docker
```

---

# Pull Requests

A Pull Request (PR) is a request to merge one branch into another.

Example:

```

feature/docker

↓

Pull Request

↓

Review

↓

Approve

↓

Merge

↓

main

```

PRs enable:

- Code Review
- CI Validation
- Team Collaboration

---

# Git Ignore

Certain files should never be committed.

Examples:

```

.venv/

.pytest_cache/

.ruff_cache/

.env

__pycache__/

```

These files are either temporary or contain sensitive information.

---

# Commit Messages

Good commit messages are concise and descriptive.

Examples:

```

Add employee schemas

Implement health endpoint

Configure GitHub Actions

Fix Ruff warnings

```

Avoid vague messages such as:

```

Update

Changes

Fix

```

---

# Best Practices

- Create one feature branch per task.
- Keep commits small and focused.
- Write meaningful commit messages.
- Never commit secrets.
- Never work directly on `main`.
- Always create Pull Requests.
- Delete feature branches after merging.

---

# Common Mistakes

## Committing `.env`

Never commit credentials.

Use `.env.example` instead.

---

## Working on `main`

Always create feature branches.

---

## Huge Commits

Avoid committing unrelated changes together.

Small commits are easier to review and debug.

---

# Summary

Git is the foundation of modern software development. It enables developers to collaborate safely, maintain project history, and integrate code changes through structured workflows such as feature branches and Pull Requests.

Understanding Git thoroughly is essential before learning Continuous Integration and Continuous Deployment because every CI/CD pipeline begins with a Git event such as a push or a Pull Request.