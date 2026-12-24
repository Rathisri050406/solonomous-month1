
import os
from decimal import Decimal

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import create_engine, select
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from models import Employee


# 1. Database connection
url = URL.create(
    "postgresql+psycopg",
    username="postgres",
    password=os.environ["DB_PASSWORD"],
    host="localhost",
    database="company_db"
)

engine = create_engine(url)

app = FastAPI()


# 2. Output schema
class EmployeeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str | None
    salary: Decimal
    department_id: int | None
    is_active: bool


# 3. Input schema for creating an employee
class EmployeeCreate(BaseModel):
    name: str
    email: str
    salary: Decimal = Field(gt=0)
    department_id: int | None = None


# 4. Input schema for updating employee salary
class EmployeeUpdate(BaseModel):
    salary: Decimal = Field(gt=0)


# 5. Database session dependency
def get_session():
    with Session(engine) as session:
        yield session


# 6. GET all active employees
@app.get("/employees", response_model=list[EmployeeOut])
def list_employees(
    session: Session = Depends(get_session)
):
    statement = select(Employee).where(
        Employee.is_active.is_(True)
    )

    employees = session.scalars(statement).all()
    return employees


# 7. GET - Search active employees by name
# Keep this BEFORE /employees/{emp_id}
@app.get("/employees/search", response_model=list[EmployeeOut])
def search_employees(
    name: str,
    session: Session = Depends(get_session)
):
    statement = select(Employee).where(
        Employee.name.ilike(f"%{name}%"),
        Employee.is_active.is_(True)
    )

    employees = session.scalars(statement).all()
    return employees
@app.get(
    "/employees/department/{dept_id}",
    response_model=list[EmployeeOut]
)
def get_employees_by_department(
    dept_id: int,
    session: Session = Depends(get_session)
):
    statement = select(Employee).where(
        Employee.department_id == dept_id,
        Employee.is_active.is_(True)
    )

    employees = session.scalars(statement).all()
    return employees

# 8. GET employee by ID
# Returns inactive employees too (for historical records)
@app.get("/employees/{emp_id}", response_model=EmployeeOut)
def get_employee(
    emp_id: int,
    session: Session = Depends(get_session)
):
    employee = session.get(Employee, emp_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


# 9. POST - Create employee
@app.post(
    "/employees",
    response_model=EmployeeOut,
    status_code=201
)
def create_employee(
    data: EmployeeCreate,
    session: Session = Depends(get_session)
):
    employee = Employee(
        name=data.name,
        email=data.email,
        salary=data.salary,
        department_id=data.department_id
    )

    session.add(employee)

    try:
        session.commit()
        session.refresh(employee)

    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already exists or invalid department ID"
        )

    return employee


# 10. PATCH - Update employee salary
@app.patch(
    "/employees/{emp_id}",
    response_model=EmployeeOut
)
def update_employee(
    emp_id: int,
    data: EmployeeUpdate,
    session: Session = Depends(get_session)
):
    employee = session.get(Employee, emp_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    if not employee.is_active:
        raise HTTPException(
            status_code=409,
            detail="Cannot update an inactive employee"
        )

    employee.salary = data.salary

    try:
        session.commit()
        session.refresh(employee)

    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=409,
            detail="Database conflict"
        )

    return employee


# 11. DELETE - Logical deactivation
@app.delete("/employees/{emp_id}")
def deactivate_employee(
    emp_id: int,
    session: Session = Depends(get_session)
):
    employee = session.get(Employee, emp_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    if not employee.is_active:
        raise HTTPException(
            status_code=409,
            detail="Employee is already deactivated"
        )

    employee.is_active = False

    session.commit()
    session.refresh(employee)

    return {
        "message": "Employee deactivated successfully",
        "employee_id": employee.id,
        "is_active": employee.is_active
    }


# 12. PUT - Reactivate employee
@app.put("/employees/{emp_id}/restore")
def reactivate_employee(
    emp_id: int,
    session: Session = Depends(get_session)
):
    employee = session.get(Employee, emp_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    if employee.is_active:
        raise HTTPException(
            status_code=409,
            detail="Employee is already active"
        )

    employee.is_active = True

    session.commit()
    session.refresh(employee)

    return {
        "message": "Employee reactivated successfully",
        "employee_id": employee.id,
        "is_active": employee.is_active
    }
