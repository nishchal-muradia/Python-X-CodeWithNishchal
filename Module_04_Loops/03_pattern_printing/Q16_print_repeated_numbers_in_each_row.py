# Q16. Print Repeated Numbers in Each Row
# Question
# Read the number of rows N. Print Repeated Numbers in Each Row.
# Sample input
# 5
# Sample output
# 1
# 22
# 333
# 4444
# 55555

size = int(input())
for row in range(1, size + 1):
    print(str(row) * row)


# Explanation
# Convert the row number to text and repeat it once per column.
