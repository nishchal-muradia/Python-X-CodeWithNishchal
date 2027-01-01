# Q19. AND, OR and XOR
# Question
# Let a = 10 and b = 12. Work out each bitwise result. Write the inputs in binary first if
# that helps.
# Given
# a & b
# a|b
# a ^ b
# ~a
# What to find
# Write the four results as decimal integers.

a = 10
b = 12
print(a & b)
print(a | b)
print(a ^ b)
print(~a)


# Explanation
# AND keeps shared 1 bits, OR keeps any 1 bit, XOR keeps differing bits, and ~a equals -a
# - 1. The results are 8, 14, 6 and -11.
