# Q4. Update a Module Counter
# Question
# Write a program with a module-level counter initially set to 0. Use global inside a
# function to increase that counter. Read a nonnegative call count, call the function that
# many times and print the counter.
# Sample input
# 3
# Sample output
# 3

counter = 0


def increase():
    global counter
    counter += 1


calls = int(input())
for index in range(calls):
    increase()
print(counter)


# Explanation
# global tells the function to assign to the counter defined at module level.
