# Q5. Three Levels of Inheritance
# Question
# Create Person with a name attribute, derive Employee with an employee ID, and derive
# Manager with a team size. Call each parent constructor with super(). Read the three
# values and print them from one manager object.
# Sample input
# Ria
# E17
# 4
# Sample output
# Ria E17 4

class Person:
    def __init__(self, name):
        self.name = name


class Employee(Person):
    def __init__(self, name, employee_id):
        super().__init__(name)
        self.employee_id = employee_id


class Manager(Employee):
    def __init__(self, name, employee_id, team_size):
        super().__init__(name, employee_id)
        self.team_size = team_size


name = input()
employee_id = input()
team_size = int(input())
manager = Manager(name, employee_id, team_size)
print(manager.name, manager.employee_id, manager.team_size)


# Explanation
# Each constructor calls its parent for the fields already handled there, then saves its
# own field.
