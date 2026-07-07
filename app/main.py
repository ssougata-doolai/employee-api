from fastapi import FastAPI

app = FastAPI(
    title="Employee Management API",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Employee Management API"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }