# Q8. Annotate a Conversion
# Question
# Write a program with cents_to_dollars(cents: int) -> float. Read a nonnegative integer
# amount in cents. Return dollars from the function and print the result with exactly two
# decimal places.
# Sample input
# 475
# Sample output
# 4.75

def cents_to_dollars(cents: int) -> float:
    return cents / 100


cents = int(input())
print(f"{cents_to_dollars(cents):.2f}")


# Explanation
# Divide cents by 100. The annotations describe the expected input and return types.
