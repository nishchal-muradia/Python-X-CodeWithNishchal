# Q4. Transpose a Grid
# Question
# Write a program that reads positive row and column counts followed by the rows of a
# rectangular grid. Turn each original column into a new row and print the result as a
# nested list.
# Sample input
# 2 3
# 1 2 3
# 4 5 6
# Sample output
# [[1, 4], [2, 5], [3, 6]]

rows, columns = map(int, input().split())
grid = []
for row in range(rows):
    grid.append(list(map(int, input().split())))

transposed = []
for column in range(columns):
    new_row = []
    for row in range(rows):
        new_row.append(grid[row][column])
    transposed.append(new_row)
print(transposed)


# Explanation
# Collect each original column into a new row.
