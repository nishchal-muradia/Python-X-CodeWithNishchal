# Q3. Keyword Arguments
# Question
# Write a program that defines book_seat(name, seat, confirmed=False). Return a message
# containing the name, seat and either Confirmed or Pending. Call the function using
# keyword arguments in a different order from the definition, and print the message.
# Sample input
# Name: Ria. Seat: B12. Confirmed: True
# Sample output
# Ria - B12 (Confirmed)

def book_seat(name, seat, confirmed=False):
    status = "Confirmed" if confirmed else "Pending"
    return f"{name} - {seat} ({status})"


print(book_seat(seat="B12", confirmed=True, name="Ria"))


# Explanation
# Keyword arguments go to the named parameters, even when the call uses a different order.
