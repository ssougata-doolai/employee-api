from fastapi import APIRouter, HTTPException

from app.schemas.employee import EmployeeCreate
from app.services.employee_service import employee_service

router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
)


@router.get("/")
def get_employees():
    return employee_service.get_all()


@router.get("/{employee_id}")
def get_employee(employee_id: int):
    employee = employee_service.get(employee_id)

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    return employee


@router.post("/")
def create_employee(employee: EmployeeCreate):
    return employee_service.create(employee)


@router.delete("/{employee_id}")
def delete_employee(employee_id: int):
    deleted = employee_service.delete(employee_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")

    return {"message": "Employee deleted"}