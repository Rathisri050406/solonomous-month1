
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


# 3. Input schema for creating an employee
class EmployeeCreate(BaseModel):
    name: str
    email: str
    salary: Decimal = Field(gt=0)
    department_id: int | None = None


# 4. Input schema for updating an employee
class EmployeeUpdate(BaseModel):
    salary: Decimal = Field(gt=0)


# 5. Database session dependency
def get_session():
    with Session(engine) as session:
        yield session


# 6. GET all employees
@app.get("/employees", response_model=list[EmployeeOut])
def list_employees(
    session: Session = Depends(get_session)
):
    employees = session.scalars(select(Employee)).all()
    return employees


# 7. GET employee by ID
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


# 8. POST - Create employee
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


# 9. PATCH - Update employee salary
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
