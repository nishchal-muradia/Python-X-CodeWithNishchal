# Q22. Weekday Number
# Question
# Use an if-elif-else chain. Read a number from 1 to 7 and print the day starting with
# Monday.
# Sample input
# 7
# Sample output
# Sunday

try:
    day = int(input())
except ValueError:
    print("Invalid input")
else:
    if day == 1:
        print('Monday')
    elif day == 2:
        print('Tuesday')
    elif day == 3:
        print('Wednesday')
    elif day == 4:
        print('Thursday')
    elif day == 5:
        print('Friday')
    elif day == 6:
        print('Saturday')
    elif day == 7:
        print('Sunday')
    else:
        print('Invalid input')


# Explanation
# Each branch matches one day number. The final branch handles invalid numbers.
