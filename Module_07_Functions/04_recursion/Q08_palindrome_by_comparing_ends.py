# Q8. Palindrome by Comparing Ends
# Question
# Write a program that defines a recursive function to check a lowercase word. An empty
# string or a single letter is a palindrome. Otherwise compare the two end letters and, if
# equal, check the middle recursively. Print the Boolean result. Assume at most 30
# letters.
# Sample input
# rotor
# Sample output
# True

def is_palindrome(word):
    if len(word) <= 1:
        return True
    if word[0] != word[-1]:
        return False
    return is_palindrome(word[1:-1])


print(is_palindrome(input()))


# Explanation
# End letters must match. Then check the smaller string between them.
