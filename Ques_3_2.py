# Name: Aastha Jha
# Roll Number: 10020
# Unit: 3
# Question Number: 3.2

# Base Class

class Employee:

    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def calculate_salary(self):
        return 0

    def display(self):
        print("\nEmployee Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Monthly Salary:", self.calculate_salary())


# Full Time Employee

class FullTimeEmployee(Employee):

    def __init__(self, name, employee_id, monthly_salary):
        super().__init__(name, employee_id)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


# Part Time Employee

class PartTimeEmployee(Employee):

    def __init__(self, name, employee_id, hours, rate):
        super().__init__(name, employee_id)
        self.hours = hours
        self.rate = rate

    def calculate_salary(self):
        return self.hours * self.rate


# Intern Employee

class Intern(Employee):

    def __init__(self, name, employee_id, stipend):
        super().__init__(name, employee_id)
        self.stipend = stipend

    def calculate_salary(self):
        return self.stipend


# Creating Employees

emp1 = FullTimeEmployee("Aastha", 101, 30000)

emp2 = PartTimeEmployee("Rahul", 102, 80, 200)

emp3 = Intern("Srishti", 103, 8000)


# Polymorphism

employees = [emp1, emp2, emp3]

print("EMPLOYEE PAYROLL SYSTEM")

total_salary = 0

for emp in employees:
    emp.display()
    total_salary += emp.calculate_salary()

print("\nTotal Monthly Payroll:", total_salary)