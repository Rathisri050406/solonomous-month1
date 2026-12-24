
import os
from decimal import Decimal

from sqlalchemy import create_engine, select
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from models import Employee


# Step 1: Database URL
url = URL.create(
    "postgresql+psycopg",
    username="postgres",
    password=os.environ["DB_PASSWORD"],
    host="localhost",
    database="company_db"
)


# Step 2: Create Engine
engine = create_engine(url)


# Step 3: Perform CRUD operations
with Session(engine) as session:

    # INSERT
    emp = Employee(
        name="Test User",
        email="testuser@example.com",
        salary=Decimal("50000"),
        department_id=1
    )

    session.add(emp)
    session.commit()

    print("Inserted Employee ID:", emp.id)


    # READ
    employee = session.get(Employee, emp.id)

    if employee is not None:
        print("Before Update:", employee.name, employee.salary)


    # UPDATE
    if employee is not None:
        employee.salary = Decimal("60000")
        session.commit()

        print("After Update:", employee.name, employee.salary)


    # DELETE
    if employee is not None:
        session.delete(employee)
        session.commit()

        print("Test User deleted successfully")


    # FINAL READ
    print("\nFINAL EMPLOYEE LIST")

    employees = session.scalars(select(Employee)).all()

    for employee in employees:
        print(
            employee.id,
            employee.name,
            employee.salary
        )
