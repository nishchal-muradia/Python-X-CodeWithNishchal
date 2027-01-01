# Q10. Apply a Conversion to Every Value
# Question
# Write a program that reads space-separated whole minute values. Use map() with a named
# function to convert each value to seconds, then print the results as a list.
# Sample input
# 1 5 10
# Sample output
# [60, 300, 600]

def to_seconds(minutes):
    return minutes * 60


minutes = list(map(int, input().split()))
seconds = list(map(to_seconds, minutes))
print(seconds)


# Explanation
# map calls the named function for each input value. Convert the result to a list to print
# it.
