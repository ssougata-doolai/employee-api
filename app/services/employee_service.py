from app.schemas.employee import Employee, EmployeeCreate


class EmployeeService:
    def __init__(self):
        self.employees = []
        self.next_id = 1

    def get_all(self):
        return self.employees

    def get(self, employee_id: int):
        for employee in self.employees:
            if employee.id == employee_id:
                return employee
        return None

    def create(self, employee: EmployeeCreate):
        new_employee = Employee(
            id=self.next_id,
            **employee.model_dump()
        )

        self.employees.append(new_employee)
        self.next_id += 1

        return new_employee

    def delete(self, employee_id: int):
        for index, employee in enumerate(self.employees):
            if employee.id == employee_id:
                del self.employees[index]
                return True
        return False


employee_service = EmployeeService()