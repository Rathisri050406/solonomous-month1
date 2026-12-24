
import os
from decimal import Decimal

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import create_engine, select
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from models import Employee


# Database connection
url = URL.create(
    "postgresql+psycopg",
    username="postgres",
    password=os.environ["DB_PASSWORD"],
    host="localhost",
    database="company_db"
)

engine = create_engine(url)

app = FastAPI()


# Pydantic response model
class EmployeeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str | None
    salary: Decimal
    department_id: int | None


# Database session dependency
def get_session():
    with Session(engine) as session:
        yield session


# GET all employees
@app.get("/employees", response_model=list[EmployeeOut])
def list_employees(session: Session = Depends(get_session)):
    employees = session.scalars(select(Employee)).all()
    return employees


# GET employee by ID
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
