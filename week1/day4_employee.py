class Employee:
    def __init__(self,name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
    def show(self):
        print(f"Name: {self.name}, Employee ID: {self.emp_id}, Salary: {self.salary}")
class Department():
    def __init__(self,name):
        self.name = name
        self.employees = []
    def add_employee(self, employee):
        self.employees.append(employee)
    def show_employees(self):
        for employee in self.employees:
            employee.show()
    def total_salary(self):
        total = 0
        for employee in self.employees:
            total += employee.salary
        return total
dept = Department("IT")
emp1=Employee("Rathi", 101, 50000)
emp2=Employee("Arun", 102, 60000)
dept.add_employee(emp1)
dept.add_employee(emp2)
dept.show_employees()
print("Total salary:", dept.total_salary())