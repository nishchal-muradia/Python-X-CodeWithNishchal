# Q3. One Result, Two Uses
# Question
# Write a program that reads two integer prices. Define total(a, b) to return the sum.
# Store its result and print both the original total and twice that total.
# Sample input
# 15 20
# Sample output
# Total: 35
# Double: 70

def total(a, b):
    return a + b


first, second = map(int, input().split())
amount = total(first, second)
print("Total:", amount)
print("Double:", amount * 2)


# Explanation
# Save the returned value once so both print statements can use it.
