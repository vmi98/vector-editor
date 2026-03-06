class Shape:
    def __init__(self, shape_id):
        self.id = shape_id

    def __str__(self):
        raise NotImplementedError("Not implemented __str__")


class Point(Shape):
    def __init__(self, x, y, shape_id):
        super().__init__(shape_id)
        self.x = x
        self.y = y

    def __str__(self):
        return f"{self.id}: Point(x={self.x}, y={self.y})"


class Line(Shape):
    pass


class Square(Shape):
    pass


class Circle(Shape):
    pass


class Triangle(Shape):
    pass
