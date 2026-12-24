import os
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

url = URL.create(
    "postgresql+psycopg",
    username="postgres",
    password=os.environ["DB_PASSWORD"],
    host="localhost",
    database="company_db",
)
engine = create_engine(url)

with engine.connect() as conn:
    result = conn.execute(text("SELECT id, name, salary FROM employees"))
    for row in result:
        print(row)