# Q25. Print a Half Diamond of Stars
# Question
# Read N. Print a Half Diamond of Stars with N rows from the top through the center.
# Sample input
# 5
# Sample output
# *
# **
# ***
# ****
# *****
# ****
# ***
# **
# *

size = int(input())
for stars in range(1, size + 1):
    print("*" * stars)
for stars in range(size - 1, 0, -1):
    print("*" * stars)


# Explanation
# Increase the star count to N, then decrease it from N - 1 so the widest row appears
# once.
