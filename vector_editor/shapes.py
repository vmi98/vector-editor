from vector_editor.factory import ShapeFactory


class Shape:
    def __init__(self, shape_id):
        self.id = shape_id

    def to_dict(self):
        data = self.__dict__.copy()
        data["type"] = self.__class__.__name__.lower()
        return data

    def __str__(self):
        raise NotImplementedError("Not implemented __str__")


@ShapeFactory.register("point", 2)
class Point(Shape):
    def __init__(self, x, y, shape_id):
        super().__init__(shape_id)
        self.x = x
        self.y = y

    def __str__(self):
        return f"{self.id}: Point(x={self.x}, y={self.y})"


@ShapeFactory.register("line", 4)
class Line(Shape):
    def __init__(self, x1, y1, x2, y2, shape_id):
        super().__init__(shape_id)
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def __str__(self):
        return f"{self.id}: Line(Start:x1={self.x1}, y1={self.y1}, End:x2={self.x2}, y2={self.y2})"


@ShapeFactory.register("square", 3)
class Square(Shape):
    def __init__(self, x, y, size, shape_id):
        super().__init__(shape_id)
        self.x = x
        self.y = y
        self.size = size

    def __str__(self):
        return f"{self.id}: Square(x={self.x}, y={self.y}, size={self.size})"


@ShapeFactory.register("circle", 3)
class Circle(Shape):
    def __init__(self, x, y, radius, shape_id):
        super().__init__(shape_id)
        self.x = x
        self.y = y
        self.radius = radius

    def __str__(self):
        return f"{self.id}: Circle(x={self.x}, y={self.y}, radius={self.radius})"


@ShapeFactory.register("triangle", 6)
class Triangle(Shape):
    def __init__(self, x1, y1, x2, y2, x3, y3, shape_id):
        super().__init__(shape_id)
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.x3 = x3
        self.y3 = y3

    def __str__(self):
        return (f"{self.id}: Triangle(x1={self.x1}, y1={self.y1},"
                f"x2={self.x2}, y2={self.y2},"
                f"x3={self.x3}, y3={self.y3})")


@ShapeFactory.register("rectangle", 4)
class Rectangle(Shape):
    def __init__(self, x, y, width, height, shape_id):
        super().__init__(shape_id)
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def __str__(self):
        return (f"{self.id}: Rectangle(x={self.x}, y={self.y},"
                f"width={self.width}, height={self.height})")


@ShapeFactory.register("oval", 4)
class Oval(Shape):
    def __init__(self, x, y, radius_x, radius_y, shape_id):
        super().__init__(shape_id)
        self.x = x
        self.y = y
        self.radius_x = radius_x
        self.radius_y = radius_y

    def __str__(self):
        return (f"{self.id}: Oval(x={self.x}, y={self.y},"
                f"radius_x={self.radius_x}, radius_y={self.radius_y})")
