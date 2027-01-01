# Q20. Print Consecutive Alphabets in a Triangle
# Question
# Read the number of rows N. Print Consecutive Alphabets in a Triangle.
# Sample input
# 5
# Sample output
# A
# B C
# D E F
# G H I J
# K L M N O

size = int(input())
position = 0
for row in range(1, size + 1):
    line = []
    for column in range(row):
        line.append(chr(ord("A") + position))
        position = (position + 1) % 26
    print(" ".join(line))


# Explanation
# Keep the letter position across rows. After Z, start again at A.
