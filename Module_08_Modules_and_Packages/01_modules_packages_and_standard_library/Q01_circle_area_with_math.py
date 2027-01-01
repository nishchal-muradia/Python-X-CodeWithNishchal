# Q1. Circle Area with math
# Question
# Write a program that reads a nonnegative radius and uses math.pi to compute the area of
# a circle. Print the area to two decimal places.
# Sample input
# 3
# Sample output
# 28.27

import math

radius = float(input())
area = math.pi * radius ** 2
print(f"{area:.2f}")


# Explanation
# The circle area is pi times radius squared. math.pi supplies the value of pi.
