# Q24. Print a Palindromic Number Pyramid
# Question
# Read the number of rows N. Print a Palindromic Number Pyramid.
# Sample input
# 5
# Sample output
#     1
#    121
#   12321
#  1234321
# 123454321

size = int(input())
for row in range(1, size + 1):
    line = " " * (size - row)
    for number in range(1, row + 1):
        line += str(number)
    for number in range(row - 1, 0, -1):
        line += str(number)
    print(line)


# Explanation
# Count up to the row number and back to 1, using the middle number once.
