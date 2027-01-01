# Q4. Return Two Results
# Question
# Write a program that reads a nonnegative number of minutes. Define
# split_minutes(minutes) to return whole hours and remaining minutes as a tuple. Unpack
# the result and print it.
# Sample input
# 135
# Sample output
# 2 h 15 min

def split_minutes(minutes):
    return minutes // 60, minutes % 60


minutes = int(input())
hours, remaining = split_minutes(minutes)
print(f"{hours} h {remaining} min")


# Explanation
# Floor division gives whole hours and the remainder gives minutes. Unpack the pair into
# two names.
