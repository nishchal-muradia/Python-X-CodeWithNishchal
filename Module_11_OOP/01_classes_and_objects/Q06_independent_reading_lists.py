# Q6. Independent Reading Lists
# Question
# Write a program with a ReadingList class. Each instance must have its own list of
# titles. Create one object for Ira and another for Dev. Add the input title to Ira's
# object and print both lists.
# Sample input
# Space Atlas
# Sample output
# Ira: ['Space Atlas']
# Dev: []

class ReadingList:
    def __init__(self):
        self.titles = []

    def add(self, title):
        self.titles.append(title)


ira = ReadingList()
dev = ReadingList()
ira.add(input())
print("Ira:", ira.titles)
print("Dev:", dev.titles)


# Explanation
# The constructor makes a new list for each object, so adding to Ira's list leaves Dev's
# empty.
