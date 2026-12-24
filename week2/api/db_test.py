import os
import psycopg

conn = psycopg.connect(
    host="localhost",
    dbname="company_db",
    user="postgres",
    password=os.environ["DB_PASSWORD"]
)

with conn:
    with conn.cursor() as cur:
        cur.execute("SELECT id, name, salary FROM employees")
        rows = cur.fetchall()

        for row in rows:
            print(row)

conn.close()