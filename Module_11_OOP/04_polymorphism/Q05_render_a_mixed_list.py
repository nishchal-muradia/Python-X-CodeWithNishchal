# Q5. Render a Mixed List
# Question
# Give Heading and Bullet classes a render() method. A heading displays its text in
# uppercase; a bullet displays a hyphen and a space before its text. Create the objects
# from the two input lines and render them by calling the same method on each.
# Sample input
# shopping list
# bananas
# Sample output
# SHOPPING LIST
# - bananas

class Heading:
    def __init__(self, text):
        self.text = text

    def render(self):
        return self.text.upper()


class Bullet:
    def __init__(self, text):
        self.text = text

    def render(self):
        return "- " + self.text


parts = [Heading(input()), Bullet(input())]
for part in parts:
    print(part.render())


# Explanation
# Each object handles its own text formatting. The loop only needs to call render.
