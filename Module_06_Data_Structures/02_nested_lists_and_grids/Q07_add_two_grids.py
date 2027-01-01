# Q7. Add Two Grids
# Question
# Write a program that reads positive row and column counts, then the rows of two integer
# grids of those dimensions. Add numbers at matching positions and print the resulting
# nested list.
# Sample input
# 2 2
# 1 2
# 3 4
# 5 6
# 7 8
# Sample output
# [[6, 8], [10, 12]]

rows, columns = map(int, input().split())
first = []
second = []
for row in range(rows):
    first.append(list(map(int, input().split())))
for row in range(rows):
    second.append(list(map(int, input().split())))

result = []
for row in range(rows):
    new_row = []
    for column in range(columns):
        new_row.append(first[row][column] + second[row][column])
    result.append(new_row)
print(result)


# Explanation
# Add cells with matching row and column indices and save them in a new grid.
