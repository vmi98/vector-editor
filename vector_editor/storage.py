import json
from vector_editor.factory import ShapeFactory


class StorageManager:
    @staticmethod
    def save(shapes, filename):
        try:
            data = []
            for shape in shapes.values():
                data.append(shape.to_dict())

            with open(filename, "w") as f:
                json.dump(data, f)
        except Exception as e:
            return f"Save error: {e}"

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

                args = [item[k] for k in sorted(item)]

                shape = ShapeFactory.create(shape_type, args, shape_id)
                shapes[shape_id] = shape
        except FileNotFoundError:
            return f"File not found: {filename}"
        except Exception as e:
            return f"Load error: {e}"

        return shapes
