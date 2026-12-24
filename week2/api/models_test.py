
import os

from sqlalchemy import create_engine, select
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from models import Employee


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
            "| Department ID:", emp.department_id
        )
