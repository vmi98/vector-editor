class ShapeManager:
    def __init__(self, factory, storage=None):
        self.shapes = {}
        self.next_id = 0
        self.factory = factory
        self.storage = storage

    def _parse_args(self, args):
        try:
            return [float(arg) for arg in args]
        except ValueError as e:
            raise ValueError("Arguments must be numbers") from e

    def add(self, args):
        if not args:
            raise ValueError("Missing shape type")

        id = self.next_id
        shape = args[0]

        try:
            parsed_args = self._parse_args(args[1:])
            shape_created = self.factory.create(shape, parsed_args, id)
        except ValueError as e:
            raise ValueError(str(e))

        self.shapes[id] = shape_created
        self.next_id += 1
        return shape_created

    def list(self):
        return self.shapes

    def delete(self, args):
        if not args:
            raise ValueError("Missing shape id")

        try:
            shape_id = int(args[0])
        except ValueError:
            raise ValueError("Shape id must be an integer")

        if shape_id not in self.shapes:
            raise ValueError(f"No shape with id {shape_id}")
        del self.shapes[shape_id]
        return f"Shape {shape_id} deleted"

    def save(self, args):
        filename = args[0] if args else "shapes.json"
        return self.storage.save(self.shapes, filename)

    def load(self, args):
        filename = args[0] if args else "shapes.json"

        self.shapes = self.storage.load(filename)

        if self.shapes:
            self.next_id = max(self.shapes) + 1
        else:
            self.next_id = 0
        return f"Loaded {len(self.shapes)} shapes"
