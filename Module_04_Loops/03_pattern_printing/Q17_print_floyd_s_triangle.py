# Q17. Print Floyd's Triangle
# Question
# Read the number of rows N. Print Floyd's Triangle.
# Sample input
# 5
# Sample output
# 1
# 2 3
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15

size = int(input())
number = 1
for row in range(1, size + 1):
    line = []
    for column in range(row):
        line.append(str(number))
        number += 1
    print(" ".join(line))


# Explanation
# Keep the counter outside the outer loop so numbers continue across rows.
