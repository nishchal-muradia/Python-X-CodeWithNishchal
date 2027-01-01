# Q8. Valid Python or Syntax Error?
# Question
# Treat the four snippets independently. Start each snippet with a = 4. For valid
# snippets, give the final value of a.
# Given
# a++
# a--
# a += 1
# a -= 1
# What to find
# Mark each snippet as valid or a syntax error. Record a when valid.

# a++ and a-- are invalid Python syntax.
print("a++: SyntaxError")
print("a--: SyntaxError")

a = 4
a += 1
print(a)

a = 4
a -= 1
print(a)


# Explanation
# The postfix snippets raise SyntaxError. Starting from 4 each time, += produces 5 and -=
# produces 3.
