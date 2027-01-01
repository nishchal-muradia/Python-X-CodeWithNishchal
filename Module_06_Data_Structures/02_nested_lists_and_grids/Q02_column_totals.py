# Q2. Column Totals
# Question
# Write a program that reads positive row and column counts followed by the rows of a
# rectangular grid. Print a list containing one sum per column, in left-to-right order.
# Sample input
# 2 3
# 1 2 3
# 4 5 6
# Sample output
# [5, 7, 9]

rows, columns = map(int, input().split())
grid = []
for row in range(rows):
    grid.append(list(map(int, input().split())))

totals = []
for column in range(columns):
    total = 0
    for row in range(rows):
        total += grid[row][column]
    totals.append(total)
print(totals)


# Explanation
# For one column, add the value at that column index from every row.
