# Q1. Make Your First Object
# Question
# Define a Book class with an __init__() method that stores one attribute named title.
# Read a full title, create a book object, and print its title by accessing the attribute.
# Sample input
# The Python Workbook
# Sample output
# The Python Workbook

class Book:
    def __init__(self, title):
        self.title = title


book = Book(input())
print(book.title)


# Explanation
# The constructor saves the title on this object. Read it back through book.title.
