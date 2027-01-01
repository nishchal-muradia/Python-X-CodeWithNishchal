# Q7. Rotate Right
# Question
# Write a program that reads a nonempty list of integers and a nonnegative step count on
# separate lines. Move the last element to the front once per step, or use slicing for the
# equivalent result. Print the rotated list.
# Sample input
# 1 2 3 4
# 6
# Sample output
# [3, 4, 1, 2]

numbers = list(map(int, input().split()))
steps = int(input()) % len(numbers)
split_at = len(numbers) - steps
print(numbers[split_at:] + numbers[:split_at])


# Explanation
# A full rotation leaves the list in place, so use the remainder of the step count. Move
# that many items from the end to the front.
