import json
from vector_editor.factory import ShapeFactory


class StorageManager:
    @staticmethod
    def save(shapes, filename):
        try:
            data = [shape.to_dict() for shape in shapes.values()]

            with open(filename, "w") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            raise RuntimeError(f"Save error: {e}")

        return f"Saved {len(data)} shapes to {filename}"

    @staticmethod
    def load(filename):
        try:
            with open(filename) as f:
                data = json.load(f)

            shapes = {}

            for item in data:
                shape_type = item.pop("type")
                shape_id = item.pop("id")
                shape = ShapeFactory.create(shape_type, list(item.values()), shape_id)
                shapes[shape_id] = shape
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {filename}")

        except Exception as e:
            raise RuntimeError(f"Load error: {e}")

        return shapes
