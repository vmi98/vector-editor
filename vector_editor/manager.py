from vector_editor.shapes import Point, Line, Square, Circle, Triangle


class ShapeManager:
    def __init__(self):
        self.shapes = {}
        self.next_id = 0

    def _parse_args(self, args):
        try:
            return [float(arg) for arg in args]
        except ValueError:
            return None

    def add(self, args):
        if not args:
            return "Missing shape type"

        id = self.next_id
        shape = args[0]
        try:
            args = self._parse_args(args[1:])
            if args is None:
                return f"Invalid arguments for {shape}"

            shapes = {"point": lambda: Point(args[0], args[1], id),
                      "line": lambda: Line(args[0], args[1], args[2], args[3], id),
                      "square": lambda: Square(args[0], args[1], args[2], id),
                      "circle": lambda: Circle(args[0], args[1], args[2], id),
                      "triangle": lambda: Triangle(args[0], args[1], args[2],
                                                   args[3], args[4], args[5], id)}
            constructor = shapes.get(shape.lower())

            if constructor is None:
                return "Unknown shape"

            shape_created = constructor()

        except IndexError:
            return f"Missing arguments for {shape}. Check required parameters."

        self.shapes[id] = shape_created
        self.next_id += 1
        return shape_created

    def list(self):
        return self.shapes

    def delete(self, args):
        if not args:
            return "Missing shape id"

        try:
            shape_id = int(args[0])
        except ValueError:
            return "Shape id must be an integer"

        if shape_id not in self.shapes:
            return f"No shape with id {shape_id}"
        del self.shapes[shape_id]
        return f"Shape {shape_id} deleted"
