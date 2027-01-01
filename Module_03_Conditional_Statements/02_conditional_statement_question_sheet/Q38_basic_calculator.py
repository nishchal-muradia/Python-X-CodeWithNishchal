# Q38. Basic Calculator
# Question
# Use match-case. Read two numbers and then an operator on separate lines. Support +, -,
# *, and /.
# Sample input
# 8
# 2
# /
# Sample output
# 4.0

try:
    first = float(input())
    second = float(input())
    operator = input()
except ValueError:
    print("Invalid input")
else:
    match operator:
        case "+":
            print(first + second)
        case "-":
            print(first - second)
        case "*":
            print(first * second)
        case "/":
            if second == 0:
                print("Cannot divide by zero")
            else:
                print(first / second)
        case _:
            print('Invalid operator')


# Explanation
# Match the operator to its calculation and check for division by zero.
