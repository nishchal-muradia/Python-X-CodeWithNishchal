# Q18. Print Continuous Digits in a Triangle
# Question
# Read the number of rows N. Print Continuous Digits in a Triangle.
# Sample input
# 5
# Sample output
# 1
# 2 3
# 4 5 6
# 7 8 9 0
# 1 2 3 4 5

size = int(input())
digit = 1
for row in range(1, size + 1):
    line = []
    for column in range(row):
        line.append(str(digit))
        digit = (digit + 1) % 10
    print(" ".join(line))


# Explanation
# Advance the digit modulo 10 so 9 is followed by 0.
