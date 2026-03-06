from vector_editor.shapes import Point, Line, Square, Circle, Triangle


class ShapeManager:
    def __init__(self):
        self.shapes = {}
        self.next_id = 0

    def add(self, args):
        id = self.next_id
        shape = args[0]
        try:
            args = [float(arg) for arg in args[1:]]
            shapes = {"point": lambda: Point(args[0], args[1], id),
                      "line": lambda: Line(args[0], args[1], args[2], args[3], id),
                      "square": lambda: Square(args[0], args[1], args[2], id),
                      "circle": lambda: Circle(args[0], args[1], args[2], id),
                      "triangle": lambda: Triangle(args[0], args[1], args[2],
                                                   args[3], args[4], args[5], id)}
            constructor = shapes.get(shape)

            if constructor is None:
                return "Unknown shape"

            shape_created = constructor()

        except (IndexError, ValueError):
            return f"Missing or invalid arguments for {shape}. Check required parameters."

        self.shapes[id] = shape_created
        self.next_id += 1
        return shape_created

    def list(self):
        return self.shapes

    def delete(self, args):
        shape_id = int(args[0])
        if shape_id not in self.shapes:
            return f"No shape with id {shape_id}"
        del self.shapes[shape_id]
        return f"Shape {shape_id} deleted"
