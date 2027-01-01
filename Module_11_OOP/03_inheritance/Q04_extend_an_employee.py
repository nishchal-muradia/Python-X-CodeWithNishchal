# Q4. Extend an Employee
# Question
# Write a program with an Employee class that stores a name and integer base salary.
# Define a SalesEmployee subclass that calls super().__init__(), stores an integer
# commission and overrides pay() to return salary plus commission. Read the three values
# and print the name and pay.
# Sample input
# Dev
# 25000
# 3500
# Sample output
# Dev 28500

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary


class SalesEmployee(Employee):
    def __init__(self, name, salary, commission):
        super().__init__(name, salary)
        self.commission = commission

    def pay(self):
        return self.salary + self.commission


name = input()
salary = int(input())
commission = int(input())
employee = SalesEmployee(name, salary, commission)
print(employee.name, employee.pay())


# Explanation
# The parent constructor stores the common fields. SalesEmployee overrides pay to add its
# commission.
