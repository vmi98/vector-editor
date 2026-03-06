from vector_editor.shapes import Point, Line, Square, Circle, Triangle


class ShapeManager:
    def __init__(self):
        self.shapes = []
        self.next_id = 0

    def add(self, args):
        id = self.next_id
        shape = args[0]
        try:
            shapes = {"point": Point(args[1], args[2], id),
                      "line": Line(args[1], args[2], args[3], args[4], id),
                      "square": Square(args[1], args[2], args[3], id),
                      "circle": Circle(args[1], args[2], args[3], id),
                      "triangle": Triangle(args[1], args[2], args[3],
                                           args[4], args[5], args[6], id)}
            shape_created = shapes.get(shape)
        except IndexError:
            return f"Missing arguments for {shape}. Check required parameters."

        if shape_created is None:
            return "Unknown shape"

        self.shapes.append(shape_created)
        self.next_id += 1
        return shape_created

    def list(self, args):
        return self.shapes

    def delete(self, args):
        shape_id = args[0]
        self.shapes = [shape for shape in self.shapes if shape_id != shape.id]
