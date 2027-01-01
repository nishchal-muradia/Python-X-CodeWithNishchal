# Q2. Reuse a Base Greeting
# Question
# Write a program with a Person class that stores a name and returns a greeting from
# greet(). Create a Student subclass that inherits that method and adds a course field
# through its constructor. Construct a student from the input and print the inherited
# greeting followed by the course.
# Sample input
# Ria
# Python
# Sample output
# Hello, Ria!
# Python

class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}!"


class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course


name = input()
course = input()
student = Student(name, course)
print(student.greet())
print(student.course)


# Explanation
# super calls the parent constructor to store the name. Student adds the course and
# inherits greet.
