class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def __eq__(self, other):
        if isinstance(other, Rectangle):
            return self.area() == other.area()
        return False

r1 = Rectangle(4, 5)  # area 24
r2 = Rectangle(4, 8)  # area 24, shape alag
print("r1 == r2 ?", r1 == r2)