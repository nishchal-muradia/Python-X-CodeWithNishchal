# Q4. Real and Imaginary Parts
# Question
# Write a program that reads the valid Python complex-number text on one line, converts it
# to a complex number and prints its real and imaginary parts with one decimal place.
# Sample input
# 3-2j
# Sample output
# Real: 3.0
# Imaginary: -2.0

number = complex(input())
print(f"Real: {number.real:.1f}")
print(f"Imaginary: {number.imag:.1f}")


# Explanation
# A complex number stores its real and imaginary parts separately.
