# Q3. Low Battery
# Question
# Write a program that reads a battery percentage from 0 to 100. Print Battery low only
# when the percentage is below 20.
# Sample input
# 20
# Sample output
# No output

battery = int(input())
if battery < 20:
    print("Battery low")


# Explanation
# The warning appears below 20, so an input of 20 prints nothing.
