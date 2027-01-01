# Q5. Independent Rows
# Question
# Write a program that reads positive row and column counts, then a valid zero-based row
# and column to edit. Create an all-zero grid and set only that position to 1. Print the
# resulting nested list.
# Sample input
# 2 3
# 0 1
# Sample output
# [[0, 1, 0], [0, 0, 0]]

rows, columns = map(int, input().split())
target_row, target_column = map(int, input().split())
grid = []
for row in range(rows):
    grid.append([0] * columns)
grid[target_row][target_column] = 1
print(grid)


# Explanation
# Create a fresh list on each pass so changing one row does not change another.
