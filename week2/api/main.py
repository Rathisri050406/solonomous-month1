
import os
import psycopg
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


def get_connection():
    return psycopg.connect(
        host="localhost",
        dbname="company_db",
        user="postgres",
        password=os.environ["DB_PASSWORD"]
    )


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


@app.get("/db/employees")
def get_db_employees():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, salary FROM employees")
            rows = cur.fetchall()

            result = []
            for row in rows:
                result.append({
                    "id": row[0],
                    "name": row[1],
                    "salary": row[2]
                })

    return result


@app.get("/db/employees/{emp_id}")
def get_db_employee(emp_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, name, salary FROM employees WHERE id = %s",
                (emp_id,)
            )
            row = cur.fetchone()

            if row is None:
                raise HTTPException(
                    status_code=404,
                    detail="Employee not found"
                )

            result = {
                "id": row[0],
                "name": row[1],
                "salary": row[2]
            }

    return result
