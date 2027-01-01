# Q35. Print an X Pattern
# Question
# Read the number of rows N. Print an X Pattern.
# Sample input
# 5
# Sample output
# *   *
#  * *
#   *
#  * *
# *   *

size = int(input())
for row in range(size):
    line = ""
    for column in range(size):
        if row == column or row + column == size - 1:
            line += "*"
        else:
            line += " "
    print(line.rstrip())


# Explanation
# Print stars where the row and column meet on either diagonal.
