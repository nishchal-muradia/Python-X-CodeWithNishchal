# Q3. Main Diagonal Total
# Question
# Write a program that reads the positive size of a square grid followed by its rows. Add
# the numbers from the top-left to the bottom-right diagonal and print their total.
# Sample input
# 3
# 2 1 0
# 4 5 9
# 8 7 6
# Sample output
# 13

size = int(input())
grid = []
for row in range(size):
    grid.append(list(map(int, input().split())))

total = 0
for index in range(size):
    total += grid[index][index]
print(total)


# Explanation
# On the main diagonal, each value has the same row and column index.
