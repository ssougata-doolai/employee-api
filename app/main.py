from fastapi import FastAPI

from app.api.v1.employee import router as employee_router

app = FastAPI(
    title="Employee Management API",
    version="1.0.0",
)

app.include_router(employee_router)


@app.get("/")
def root():
    return {"message": "Welcome to Employee Management API"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/version")
def version():
    return {
        "version": app.version
    }