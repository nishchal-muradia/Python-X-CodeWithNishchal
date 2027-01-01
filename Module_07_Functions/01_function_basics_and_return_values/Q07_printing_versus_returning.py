# Q7. Printing Versus Returning
# Question
# Write two functions that each receive an integer. The first prints the square and
# returns implicitly. The second returns the square without printing. Call both with the
# input value; after each call, print the returned value.
# Sample input
# 4
# Sample output
# 16
# None
# 16

def print_square(number):
    print(number * number)


def return_square(number):
    return number * number


number = int(input())
printed_result = print_square(number)
print(printed_result)
returned_result = return_square(number)
print(returned_result)


# Explanation
# A print call displays the square, but the first function reaches its end and returns
# None. The second passes its square back to the caller.
