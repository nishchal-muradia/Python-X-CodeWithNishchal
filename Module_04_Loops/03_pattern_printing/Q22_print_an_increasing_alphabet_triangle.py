# Q22. Print an Increasing Alphabet Triangle
# Question
# Read the number of rows N. Print an Increasing Alphabet Triangle.
# Sample input
# 5
# Sample output
# A
# AB
# ABC
# ABCD
# ABCDE

size = int(input())
for row in range(1, size + 1):
    line = ""
    for column in range(row):
        line += chr(ord("A") + column % 26)
    print(line)


# Explanation
# Restart at A on each row and append one letter for every column.
