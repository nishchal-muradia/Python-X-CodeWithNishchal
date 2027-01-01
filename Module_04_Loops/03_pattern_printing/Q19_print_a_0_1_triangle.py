# Q19. Print a 0-1 Triangle
# Question
# Read the number of rows N. Print a 0-1 Triangle.
# Sample input
# 5
# Sample output
# 1
# 01
# 101
# 0101
# 10101

size = int(input())
for row in range(1, size + 1):
    line = ""
    for column in range(row):
        line += str((row + column) % 2)
    print(line)


# Explanation
# The remainder of row + column after division by two alternates between 1 and 0.
