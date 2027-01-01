# Q3. Find the Nearest Name
# Question
# Set label to module at the top level and to outer inside outer(). Define a nested
# inner() that prints label without assigning to it. Call inner from outer. Then print the
# top-level label.
# Sample input
# No input
# Sample output
# outer
# module

label = "module"


def outer():
    label = "outer"

    def inner():
        print(label)

    inner()


outer()
print(label)


# Explanation
# inner finds label in outer. After outer finishes, the top-level print still uses the
# module value.
