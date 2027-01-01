# Q14. Print Alternating Stars and Blank Spaces
# Question
# Read the number of rows N. Print Alternating Stars and Blank Spaces.
# Sample input
# 5
# Sample output
#         *
#       * *
#     * * *
#   * * * *
# * * * * *

size = int(input())
for row in range(1, size + 1):
    stars = " ".join(["*"] * row)
    print("  " * (size - row) + stars)


# Explanation
# Join the stars with single gaps and add two leading spaces for each missing star.
