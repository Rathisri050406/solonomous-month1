
import os

from sqlalchemy import create_engine, select
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from models import Employee, Department


# Step 1: Create database URL
url = URL.create(
    "postgresql+psycopg",
    username="postgres",
    password=os.environ["DB_PASSWORD"],
    host="localhost",
    database="company_db"
)


# Step 2: Create Engine
engine = create_engine(url)


# Step 3: Create Session
with Session(engine) as session:

    # Step 4: Fetch all employees
    rows = session.scalars(select(Employee)).all()

    # Step 5: Print employee details
    print("EMPLOYEE DETAILS")

    for emp in rows:
        print(
            "ID:", emp.id,
            "| Name:", emp.name,
            "| Email:", emp.email,
            "| Salary:", emp.salary,
            "| Department:",
            emp.department.name if emp.department else "No department"
        )

    # Step 6: Fetch all departments
    departments = session.scalars(select(Department)).all()

    print("\nDEPARTMENT AND EMPLOYEES")

    for dept in departments:
        print("\nDepartment:", dept.name)

        for emp in dept.employees:
            print("  Employee:", emp.name)
