# Q2. Student Details
# Question
# Write a program with a Student class that stores a name and integer score through
# __init__. Add a method that returns a formatted description. Read both values on
# separate lines and print the method result.
# Sample input
# Meera
# 88
# Sample output
# Meera scored 88

class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def description(self):
        return f"{self.name} scored {self.score}"


name = input()
score = int(input())
student = Student(name, score)
print(student.description())


# Explanation
# The method uses the name and score already stored on the student.
