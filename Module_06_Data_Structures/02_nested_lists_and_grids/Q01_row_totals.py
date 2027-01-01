# Q1. Row Totals
# Question
# Write a program that reads positive row and column counts, then reads one row of
# integers per line. Store the rows as a list of lists and print a list containing one sum
# per row.
# Sample input
# 2 3
# 1 2 3
# 8 0 -1
# Sample output
# [6, 7]

rows, columns = map(int, input().split())
grid = []
for row in range(rows):
    grid.append(list(map(int, input().split())))

totals = []
for row in grid:
    totals.append(sum(row))
print(totals)


# Explanation
# Store each input row as a list. Then add the values from one row at a time.
