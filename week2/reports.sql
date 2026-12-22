INSERT INTO EMPLOYEES (NAME, EMAIL, SALARY, DEPARTMENT_ID) VALUES
('Rathi', 'rajarathisri@gmail.com', 50000, 1),
('John Doe', 'john.doe@gmail.com', 60000, 1),
('Jane Smith', 'jane.smith@gmail.com', 55000, 3),
('Alice Johnson', 'alice.johnson@gmail.com', 58000, 3);
SELECT e.name,e.salary,d.name from employees e
JOIN departments d ON e.department_id = d.id;
INSERT INTO DEPARTMENTS (NAME) VALUES ('Finance');