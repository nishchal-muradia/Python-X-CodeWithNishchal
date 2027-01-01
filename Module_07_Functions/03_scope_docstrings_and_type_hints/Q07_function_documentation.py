# Q7. Function Documentation
# Question
# Define minutes_to_seconds(minutes) with the docstring Convert minutes to seconds. Read
# an integer. Print the docstring and the function's result, one per line.
# Sample input
# 4
# Sample output
# Convert minutes to seconds.
# 240

def minutes_to_seconds(minutes):
    """Convert minutes to seconds."""
    return minutes * 60


minutes = int(input())
print(minutes_to_seconds.__doc__)
print(minutes_to_seconds(minutes))


# Explanation
# The first string inside the function is its docstring. Read it through __doc__.
