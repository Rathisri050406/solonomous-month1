SELECT * FROM departments;
INSERT INTO departments (name) VALUES ('HR'),('IT'),('Finance');
INSERT INTO employees (name, email, salary, department_id)
VALUES ('Rathi', 'rathi@test.com', 50000, 1),
       ('John Doe', 'john.doe@test.com', 60000, 2),
       ('Jane Smith', 'jane.smith@test.com', 55000, 3);
SELECT * FROM employees;
SELECT name, salary FROM employees WHERE salary > 40000;
SELECT * FROM employees ORDER BY salary DESC;
UPDATE employees SET salary = 55000 WHERE id = 1;
DELETE FROM employees WHERE id = 3;