# Q21. Calculator Menu
# Question
# Write a program that reads two integers and an operator on separate lines. Use match for
# +, -, * and /. Print the result to two decimal places. Print Cannot divide by zero for a
# zero divisor and Invalid operator for unrecognized operators.
# Sample input
# 8
# 2
# /
# Sample output
# 4.00

first = int(input())
second = int(input())
operator = input()
match operator:
    case "+":
        print(f"{first + second:.2f}")
    case "-":
        print(f"{first - second:.2f}")
    case "*":
        print(f"{first * second:.2f}")
    case "/":
        if second == 0:
            print("Cannot divide by zero")
        else:
            print(f"{first / second:.2f}")
    case _:
        print("Invalid operator")


# Explanation
# Match the operator to one calculation. Check the divisor before dividing.
