# docs/06-postgresql.md

# PostgreSQL

---

# What is PostgreSQL?

PostgreSQL is an open-source Relational Database Management System (RDBMS).

It stores structured data inside tables and supports SQL for querying and managing data.

Unlike simple file storage, PostgreSQL provides:

- Transactions
- Constraints
- Indexes
- Relationships
- ACID Compliance
- High Reliability

---

# Why PostgreSQL?

Initially, our Employee API stored data in memory.

```
Application

↓

Dictionary

↓

Restart

↓

Data Lost
```

This approach is useful for learning APIs but not suitable for production.

A database solves this problem.

```
Application

↓

PostgreSQL

↓

Persistent Storage
```

---

# Why PostgreSQL Instead of SQLite?

SQLite

- Single file
- Lightweight
- No server

PostgreSQL

- Dedicated database server
- Multiple users
- Better concurrency
- Production ready

For cloud deployment, PostgreSQL is the better choice.

---

# Relational Database

A relational database stores information inside tables.

Example

```
Employees

----------------------

ID

Name

Email

Department
```

Each row represents one employee.

---

# Primary Key

Every table should uniquely identify each row.

Example

```
Employee ID
```

No two employees should have the same ID.

---

# SQL

SQL stands for

Structured Query Language.

Examples

Create

```sql
CREATE TABLE employees (...);
```

Insert

```sql
INSERT INTO employees ...
```

Read

```sql
SELECT * FROM employees;
```

Update

```sql
UPDATE employees ...
```

Delete

```sql
DELETE FROM employees ...
```

---

# PostgreSQL in Docker

Instead of installing PostgreSQL directly on our computer,

Docker downloads the official PostgreSQL image.

```
Docker Hub

↓

postgres:17

↓

Container

↓

Database
```

Advantages

- Easy installation
- Consistent version
- Easy upgrades
- Easy removal

---

# Database Container

Our Compose file contains

```yaml
postgres:
```

This service creates a PostgreSQL server.

---

# Environment Variables

PostgreSQL requires initial configuration.

Examples

```yaml
POSTGRES_USER

POSTGRES_PASSWORD

POSTGRES_DB
```

Docker automatically creates the database during startup.

---

# Persistent Storage

Without volumes

```
Delete Container

↓

Delete Database
```

With volumes

```
Delete Container

↓

Volume Remains

↓

Database Safe
```

This is why we created

```
postgres_data
```

---

# Connecting FastAPI to PostgreSQL

Instead of using localhost,

our application connects using the service name.

Example

```
Host

↓

postgres
```

because Docker Compose automatically provides DNS.

---

# Connection String

Typical PostgreSQL connection string

```
postgresql://user:password@postgres:5432/employees
```

Components

```
Protocol

↓

Username

↓

Password

↓

Host

↓

Port

↓

Database
```

---

# Default PostgreSQL Port

```
5432
```

Docker maps this internally.

---

# Accessing PostgreSQL

Enter container

```bash
docker exec -it employee-db bash
```

Open PostgreSQL shell

```bash
psql -U postgres
```

Now SQL commands can be executed.

---

# Checking Databases

```sql
\l
```

List all databases.

---

# Checking Tables

```sql
\dt
```

Shows all tables.

---

# Exit PostgreSQL

```sql
\q
```

---

# Why Use Docker for Databases?

Without Docker

- Install PostgreSQL
- Configure users
- Configure services
- Handle version conflicts

With Docker

```
docker compose up
```

Everything is ready.

---

# Advantages

- Consistent environment
- Easy setup
- Isolated database
- Persistent storage
- Production similarity

---

# Best Practices

- Never hardcode passwords.
- Always use volumes.
- Use environment variables.
- Backup production databases.
- Keep credentials outside Git.

---

# Common Mistakes

- Forgetting volumes
- Deleting containers without backups
- Using localhost inside Docker
- Committing database passwords
- Ignoring backups

---

# Future Improvements

As the project evolves we will add

- SQLAlchemy ORM
- Alembic Migrations
- Database Indexing
- Connection Pooling
- Database Backups
- Managed PostgreSQL on AWS RDS

---

# Summary

PostgreSQL provides reliable and persistent data storage for our application. By running PostgreSQL inside Docker Compose, we gain a reproducible development environment that closely resembles real production deployments while keeping installation and configuration simple.