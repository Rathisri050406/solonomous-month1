INSERT INTO EMPLOYEES (NAME, EMAIL, SALARY, DEPARTMENT_ID) VALUES
('Rathi', 'rajarathisri@gmail.com', 50000, 1),
('John Doe', 'john.doe@gmail.com', 60000, 1),
('Jane Smith', 'jane.smith@gmail.com', 55000, 3),
('Alice Johnson', 'alice.johnson@gmail.com', 58000, 3);
SELECT e.name,e.salary,d.name from employees e
JOIN departments d ON e.department_id = d.id;
INSERT INTO DEPARTMENTS (NAME) VALUES ('Finance');
insert into employees (name,email,salary,department_id) values ('Ravi','ravi@gmail.com',70000,3);
select d.name,e.name from departments d 
left join employees e on d.id = e.department_id;
SELECT d.name, COUNT(e.id), AVG(salary)
FROM departments d
LEFT JOIN employees e ON e.department_id = d.id
GROUP BY d.name;
SELECT d.name, AVG(salary)
FROM departments d
LEFT JOIN employees e ON d.id = e.department_id
GROUP BY d.name
HAVING AVG(salary) > 50000;
SELECT e.name, e.salary
FROM employees e
ORDER BY e.salary DESC
LIMIT 1;