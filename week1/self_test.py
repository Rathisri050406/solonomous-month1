class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")
s1=Student("Rathi",90)
s2=Student("Arun",80)
s1.display()
s2.display()