class Employee:
    def __init__(self,name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
    def show(self):
        print(f"Name: {self.name}, Employee ID: {self.emp_id}, Salary: {self.salary}")
s1=Employee("Rathi", 101, 50000)
s2=Employee("Arun", 102, 60000)
s1.show()
s2.show()