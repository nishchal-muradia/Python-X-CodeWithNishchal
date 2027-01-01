# Q15. Print Numbers in an Increasing Sequence
# Question
# Read the number of rows N. Print Numbers in an Increasing Sequence.
# Sample input
# 5
# Sample output
# 1
# 12
# 123
# 1234
# 12345

size = int(input())
for row in range(1, size + 1):
    line = ""
    for number in range(1, row + 1):
        line += str(number)
    print(line)


# Explanation
# Start each row at 1 and stop at its row number.
