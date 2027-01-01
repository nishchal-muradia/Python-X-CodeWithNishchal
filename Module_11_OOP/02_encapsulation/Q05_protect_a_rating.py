# Q5. Protect a Rating
# Question
# Write a program with a Review class. Use a property and setter to accept integer ratings
# from 1 through 5. Start with a rating of 3, then read an update. For an invalid update,
# catch the raised ValueError, print Invalid rating and leave the old rating in place.
# Always print the current rating.
# Sample input
# 8
# Sample output
# Invalid rating
# Rating: 3

class Review:
    def __init__(self):
        self._rating = 3

    @property
    def rating(self):
        return self._rating

    @rating.setter
    def rating(self, value):
        if not 1 <= value <= 5:
            raise ValueError("Invalid rating")
        self._rating = value


review = Review()
try:
    review.rating = int(input())
except ValueError:
    print("Invalid rating")
print("Rating:", review.rating)


# Explanation
# The setter validates before assigning, so an invalid update leaves the old rating in
# place.
