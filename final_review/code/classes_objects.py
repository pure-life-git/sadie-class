class Shape:
    def __init__(self, color):
        self.color = color

    def area(self):
        raise NotImplementedError("Not implemented by parent class")


class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

    def area(self):
        return 3.14 * self.radius**2


class Square(Shape):
    def __init__(self, color, side_length):
        super().__init__(color)
        self.side_length = side_length

    def area(self):
        return self.side_length * 2


random_shape = Shape("red")
circle_one = Circle("blue", 4)
square_one = Square("green", 3)
try:
    print(random_shape.area())
except NotImplementedError as e:
    print(e)
print(circle_one.area())
print(square_one.area())
