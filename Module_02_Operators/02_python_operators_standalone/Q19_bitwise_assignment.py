# Q19. Bitwise Assignment
# Question
# Evaluate the updates in order. Record the value of mask after every update.
# Given
# mask = 10
# mask |= 1
# mask &= 7
# mask ^= 2
# mask <<= 1
# mask >>= 2
# What to find
# Record the five updated values in order.

mask = 10
mask |= 1
print(mask)
mask &= 7
print(mask)
mask ^= 2
print(mask)
mask <<= 1
print(mask)
mask >>= 2
print(mask)


# Explanation
# Each operation updates the current mask. The values are 11, 3, 1, 2 and 0.
