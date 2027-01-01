# Q10. Ticket Capacity Error
# Question
# Write a program with reserve(remaining, requested). Raise a user-defined CapacityError
# with Not enough seats when the requested positive integer exceeds the remaining
# nonnegative seat count. Otherwise return the leftover count. Catch the error in the
# caller and print the message or remaining seats.
# Sample input
# 3 5
# Sample output
# Not enough seats

class CapacityError(Exception):
    pass


def reserve(remaining, requested):
    if requested > remaining:
        raise CapacityError("Not enough seats")
    return remaining - requested


remaining, requested = map(int, input().split())
try:
    print(reserve(remaining, requested))
except CapacityError as error:
    print(error)


# Explanation
# Raise CapacityError when the request is larger than the available seat count.
