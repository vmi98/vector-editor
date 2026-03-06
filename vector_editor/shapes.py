class Shape:
    def __init__(self, shape_id):
        self.id = shape_id

    def __str__(self):
        raise NotImplementedError("Not implemented __str__")


class Point(Shape):
    pass


class Line(Shape):
    pass


class Square(Shape):
    pass


class Circle(Shape):
    pass


class Triangle(Shape):
    pass
