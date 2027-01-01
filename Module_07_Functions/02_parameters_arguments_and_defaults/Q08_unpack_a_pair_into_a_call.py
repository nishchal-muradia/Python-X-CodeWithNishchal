# Q8. Unpack a Pair into a Call
# Question
# Write a program that defines distance_cost(km, rate) returning their product. Read two
# nonnegative integers into a tuple. Unpack the tuple into the function call using * and
# print the result.
# Sample input
# 7 20
# Sample output
# 140

def distance_cost(km, rate):
    return km * rate


details = tuple(map(int, input().split()))
print(distance_cost(*details))


# Explanation
# The star in the call sends the tuple elements as two separate arguments.
