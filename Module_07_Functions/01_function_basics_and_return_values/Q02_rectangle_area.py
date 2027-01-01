# Q2. Rectangle Area
# Question
# Write a program that reads two positive integers. Define area(length, width) to return
# their product. Call it from the main part of the program and print the returned value.
# Sample input
# 7 4
# Sample output
# 28

def area(length, width):
    return length * width


length, width = map(int, input().split())
print(area(length, width))


# Explanation
# The function returns length times width so the caller can print the result.
