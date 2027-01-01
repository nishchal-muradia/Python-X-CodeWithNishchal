# Q41. Days in a Month
# Question
# Use match-case. Read a month number and print 31 Days, 30 Days, or 28/29 Days for
# February.
# Sample input
# 2
# Sample output
# 28/29 Days

try:
    month = int(input())
except ValueError:
    print("Invalid input")
else:
    match month:
        case 1 | 3 | 5 | 7 | 8 | 10 | 12:
            print("31 Days")
        case 4 | 6 | 9 | 11:
            print("30 Days")
        case 2:
            print("28/29 Days")
        case _:
            print('Invalid input')


# Explanation
# Group the months with the same day count and handle February on its own.
