# Q5. Count Constructed Objects
# Question
# Write a program with a Book class that keeps a shared count of how many objects have
# been constructed. Read one or more book titles separated by commas, create a separate
# object for each, and print the class-level total.
# Sample input
# Python Basics,Short Stories
# Sample output
# 2

class Book:
    count = 0

    def __init__(self, title):
        self.title = title
        Book.count += 1


titles = input().split(",")
books = []
for title in titles:
    books.append(Book(title))
print(Book.count)


# Explanation
# The class variable belongs to Book. Every constructor call increases the same shared
# count.
