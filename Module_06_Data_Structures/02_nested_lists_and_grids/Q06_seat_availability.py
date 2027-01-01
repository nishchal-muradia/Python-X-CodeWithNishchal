# Q6. Seat Availability
# Question
# Write a program that reads positive row and column counts followed by rows of 0s and 1s.
# A 0 represents an open seat. Print the zero-based coordinates of the first open seat
# scanning each row left to right, or Full if every seat is taken.
# Sample input
# 2 3
# 1 1 1
# 1 0 0
# Sample output
# 1 1

rows, columns = map(int, input().split())
grid = []
for row in range(rows):
    grid.append(list(map(int, input().split())))

found = False
for row in range(rows):
    for column in range(columns):
        if grid[row][column] == 0:
            print(row, column)
            found = True
            break
    if found:
        break
if not found:
    print("Full")


# Explanation
# Scan in row order and stop both loops when the first zero is found.
