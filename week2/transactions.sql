
BEGIN;

UPDATE employees
SET salary = salary + 10000;

SELECT name, salary
FROM employees;

ROLLBACK;

SELECT * FROM employees;


BEGIN;

UPDATE employees
SET salary = salary + 5000
WHERE id = 5;

COMMIT;

SELECT name, salary
FROM employees
WHERE id = 5;


BEGIN;

INSERT INTO employees
(name, email, salary, department_id)
VALUES
('Raja', 'rrathisri@gmail.com', 50000, 1);

INSERT INTO employees
(name, email, salary, department_id)
VALUES
('Ramya', 'ramya@gmail.com', 50000, 99);

ROLLBACK;

SELECT * FROM employees;
