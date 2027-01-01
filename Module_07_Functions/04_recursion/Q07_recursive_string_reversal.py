# Q7. Recursive String Reversal
# Question
# Write a recursive function that returns the reversed input text. Use the empty string as
# the base case. Assume the input contains at most 30 characters. Print the returned
# string.
# Sample input
# python
# Sample output
# nohtyp

def reverse_text(text):
    if text == "":
        return ""
    return reverse_text(text[1:]) + text[0]


print(reverse_text(input()))


# Explanation
# Reverse the text after the first character, then put that first character at the end.
