# Q4. One Counter per Object
# Question
# Write a program with a Counter class that starts each instance at 0. Add a method that
# increases that instance's count by 1. Read two nonnegative counts and call the method
# that many times on two separate objects. Print both final counts.
# Sample input
# 3 1
# Sample output
# 3 1

class Counter:
    def __init__(self):
        self.count = 0

    def increase(self):
        self.count += 1


first_count, second_count = map(int, input().split())
first = Counter()
second = Counter()
for index in range(first_count):
    first.increase()
for index in range(second_count):
    second.increase()
print(first.count, second.count)


# Explanation
# Each Counter object starts with its own count. Calling increase affects only that
# object.
