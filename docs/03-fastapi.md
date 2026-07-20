# docs/03-fastapi.md

# FastAPI

---

# What is FastAPI?

FastAPI is a modern, high-performance Python web framework used to build REST APIs.

It is built on top of:

- Starlette (Web Framework)
- Pydantic (Data Validation)

Unlike older frameworks like Flask or Django, FastAPI automatically validates request data, generates API documentation, and provides excellent performance with very little code.

It is one of the most popular frameworks for developing backend APIs in Python.

---

# Why FastAPI?

Before FastAPI became popular, developers commonly used Flask or Django.

Although these frameworks are powerful, they require additional libraries for:

- Data validation
- API documentation
- Type checking
- Request parsing

FastAPI provides these features out of the box.

Advantages:

- Extremely fast
- Automatic validation
- Automatic Swagger UI
- Automatic OpenAPI documentation
- Async support
- Easy to learn
- Type hint support

---

# What is an API?

API stands for **Application Programming Interface**.

An API acts as a communication bridge between two software applications.

Example:

```
Mobile App

↓

HTTP Request

↓

FastAPI Server

↓

Database

↓

Response

↓

Mobile App
```

The client never interacts directly with the database.

Everything goes through the API.

---

# REST API

Our project uses REST architecture.

REST stands for:

Representational State Transfer.

REST APIs communicate using HTTP.

Common HTTP methods are:

| Method | Purpose |
|----------|-------------------|
| GET | Read Data |
| POST | Create Data |
| PUT | Update Data |
| PATCH | Partial Update |
| DELETE | Delete Data |

Example:

```
GET /employees

Returns all employees.
```

```
POST /employees

Creates a new employee.
```

---

# FastAPI Project Structure

Our project follows a modular structure.

```
app/

├── api/
├── schemas/
├── services/
└── main.py
```

Each folder has a specific responsibility.

---

## main.py

This is the application's entry point.

Example:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "healthy"}
```

---

# Path Operations

Each API endpoint is called a Path Operation.

Example:

```python
@app.get("/employees")
```

means

"When someone sends a GET request to `/employees`, execute this function."

---

# Request

Client sends:

```
GET /health
```

Server receives it.

---

# Response

Server returns

```json
{
    "status": "healthy"
}
```

This is automatically converted into JSON.

---

# Path Parameters

Example:

```python
@app.get("/employees/{id}")
```

Request

```
GET /employees/10
```

Here

```
id = 10
```

---

# Query Parameters

Example

```
GET /employees?page=2
```

```
page
```

is a query parameter.

---

# Request Body

POST requests usually contain JSON.

Example

```json
{
    "name":"John",
    "age":30
}
```

FastAPI automatically converts JSON into Python objects.

---

# Pydantic Models

FastAPI uses Pydantic for validation.

Example

```python
class Employee(BaseModel):
    name: str
    age: int
```

If the client sends

```json
{
    "name":123
}
```

FastAPI returns

```
422 Validation Error
```

without writing any validation code.

---

# Automatic API Documentation

One of FastAPI's biggest advantages.

After starting the server

visit

```
http://localhost:8000/docs
```

Swagger UI appears automatically.

You can

- Test APIs
- Read documentation
- Send requests
- View responses

without installing Postman.

---

# Running the Application

Using uv

```bash
uv run uvicorn app.main:app --reload
```

Explanation:

```
uv run
```

Runs inside project's virtual environment.

```
uvicorn
```

ASGI server.

```
app.main:app
```

Python module:

```
app/main.py

↓

app object
```

```
--reload
```

Automatically reloads server after code changes.

---

# Health Endpoint

Our project contains

```
GET /health
```

Purpose

- Container health check
- CI testing
- Monitoring
- Kubernetes readiness probes (future)

Response

```json
{
    "status":"healthy"
}
```

---

# Why Keep the API Simple?

The objective of this repository is DevOps.

Instead of spending weeks building backend logic, we intentionally built a minimal API.

This allows us to focus on

- Docker
- CI/CD
- Cloud
- Deployment
- Infrastructure

rather than business logic.

---

# Best Practices

- Keep endpoints small.
- Use schemas for validation.
- Separate business logic.
- Avoid writing everything in main.py.
- Use proper HTTP status codes.
- Keep APIs stateless.

---

# Summary

FastAPI provides an excellent balance between simplicity and performance.

Although the API in this project is intentionally small, it demonstrates all the essential components required for containerization, automated testing, and cloud deployment.