# Q39. Match a Month
# Question
# Use match-case. Match a number from 1 to 12 to January through December.
# Sample input
# 12
# Sample output
# December

try:
    month = int(input())
except ValueError:
    print("Invalid input")
else:
    match month:
        case 1:
            print('January')
        case 2:
            print('February')
        case 3:
            print('March')
        case 4:
            print('April')
        case 5:
            print('May')
        case 6:
            print('June')
        case 7:
            print('July')
        case 8:
            print('August')
        case 9:
            print('September')
        case 10:
            print('October')
        case 11:
            print('November')
        case 12:
            print('December')
        case _:
            print('Invalid input')


# Explanation
# Each case prints one month. The fallback handles numbers outside 1 through 12.
