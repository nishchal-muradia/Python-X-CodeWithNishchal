# Q3. Named Book Record
# Question
# Write a program that defines a namedtuple called Book with title and price fields. Read
# a full title and an integer price on separate lines. Build a record and print each field
# by name.
# Sample input
# Space Atlas
# 220
# Sample output
# Space Atlas
# 220

from collections import namedtuple

Book = namedtuple("Book", ["title", "price"])
title = input()
price = int(input())
book = Book(title, price)
print(book.title)
print(book.price)


# Explanation
# A namedtuple lets you access the two values by their field names.
