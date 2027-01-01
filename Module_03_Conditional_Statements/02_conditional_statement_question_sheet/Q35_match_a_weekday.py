# Q35. Match a Weekday
# Question
# Use match-case. Match a number from 1 to 7 to Monday through Sunday.
# Sample input
# 2
# Sample output
# Tuesday

try:
    day = int(input())
except ValueError:
    print("Invalid input")
else:
    match day:
        case 1:
            print('Monday')
        case 2:
            print('Tuesday')
        case 3:
            print('Wednesday')
        case 4:
            print('Thursday')
        case 5:
            print('Friday')
        case 6:
            print('Saturday')
        case 7:
            print('Sunday')
        case _:
            print('Invalid input')


# Explanation
# Match each number to its corresponding weekday.
