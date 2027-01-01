# Q5. Print a Rectangle of Stars
# Question
# Read the row and column counts on one line. Print a Rectangle of Stars.
# Sample input
# 4 6
# Sample output
# ******
# ******
# ******
# ******

rows, columns = map(int, input().split())
for row in range(rows):
    print("*" * columns)


# Explanation
# Repeat a line of the chosen width once for every row.
