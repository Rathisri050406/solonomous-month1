from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/hello")
def hello():
    return {"message": "Hello Rathi"}

@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return {"result": a + b}

class Employee(BaseModel):
    name: str
    salary: float = Field(gt=0)

employees = []

@app.post("/employees", status_code=201)
def add_employee(employee: Employee):
    employees.append(employee)
    return employee

@app.get("/employees")
def get_employees():
    return employees

@app.get("/employees/{emp_id}")
def get_employee(emp_id: int):
    if emp_id >= len(employees) or emp_id < 0:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )
    return employees[emp_id]