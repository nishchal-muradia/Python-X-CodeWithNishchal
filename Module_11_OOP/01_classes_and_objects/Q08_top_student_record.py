# Q8. Top Student Record
# Question
# Write a program with a Student class that stores a one-word name and integer score. Read
# a positive record count followed by that many records, store the objects in a list, and
# print the highest-scoring student's name and score. For ties, choose the first record
# entered.
# Sample input
# 3
# Dev 82
# Ria 91
# Ira 91
# Sample output
# Ria 91

class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score


count = int(input())
students = []
for index in range(count):
    name, score = input().split()
    students.append(Student(name, int(score)))

best = students[0]
for student in students:
    if student.score > best.score:
        best = student
print(best.name, best.score)


# Explanation
# Replace the best student only for a strictly higher score, so the first student wins a
# tie.
