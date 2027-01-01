# Q27. Print a Reverse Number Pyramid
# Question
# Read the number of rows N. Print a Reverse Number Pyramid.
# Sample input
# 5
# Sample output
#     5
#    545
#   54345
#  5432345
# 543212345

size = int(input())
for row in range(1, size + 1):
    line = " " * (size - row)
    middle = size - row + 1
    for number in range(size, middle - 1, -1):
        line += str(number)
    for number in range(middle + 1, size + 1):
        line += str(number)
    print(line)


# Explanation
# Count down from N on each row, then mirror the numbers around the middle number.
