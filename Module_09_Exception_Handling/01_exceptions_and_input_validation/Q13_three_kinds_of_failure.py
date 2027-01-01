# Q13. Three Kinds of Failure
# Question
# Run each snippet separately. Identify the exception type and change the operation or its
# input so the snippet completes. Keep the intent of each snippet.
# Given
# int("six")
# "age: " + 7
# [10, 20][2]
# What to find
# For each snippet, record the exception type and one corrected version.

print(int("6"))
print("age: " + str(7))
print([10, 20][1])


# Explanation
# int("six") raises ValueError, adding text and an integer raises TypeError, and index 2
# is out of range for a two-item list. The corrected operations print 6, age: 7, and 20.
