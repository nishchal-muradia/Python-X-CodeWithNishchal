# Q37. Grade Remarks
# Question
# Use match-case. Match A, B, C, D and F to Excellent, Good, Average, Poor and Fail. Use
# Invalid Grade for other letters.
# Sample input
# C
# Sample output
# Average

grade = input().strip().upper()
match grade:
    case 'A':
        print('Excellent')
    case 'B':
        print('Good')
    case 'C':
        print('Average')
    case 'D':
        print('Poor')
    case 'F':
        print('Fail')
    case _:
        print('Invalid Grade')


# Explanation
# Each case maps one grade to its exact remark.
