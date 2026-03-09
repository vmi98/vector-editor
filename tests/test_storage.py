import json
from vector_editor.storage import StorageManager
from vector_editor.shapes import Circle


def test_save_creates_file(tmp_path):
    shapes = {
        0: Circle(0, 0, 5, 0)
    }

    file = tmp_path / "shapes.json"

    StorageManager.save(shapes, file)

    assert file.exists()

    with open(file) as f:
        data = json.load(f)

    assert len(data) == 1
    assert data[0]["type"] == "circle"


def test_load_restores_shapes(tmp_path):
    data = [
        {"id": 0, "x": 0, "y": 0, "radius": 5, "type": "circle"}
    ]

    file = tmp_path / "shapes.json"

    with open(file, "w") as f:
        json.dump(data, f)

    shapes = StorageManager.load(file)

    assert len(shapes) == 1
    assert isinstance(shapes[0], Circle)


def test_save_and_load_cycle(tmp_path):
    shapes = {
        0: Circle(1, 2, 3, 0)
    }

    file = tmp_path / "shapes.json"

    StorageManager.save(shapes, file)

    loaded_shapes = StorageManager.load(file)

    assert len(loaded_shapes) == 1

    circle = loaded_shapes[0]

    assert circle.x == 1
    assert circle.y == 2
    assert circle.radius == 3


def test_load_multiple_shapes(tmp_path):
    data = [
        {"id": 0, "x": 0, "y": 0, "radius": 5, "type": "circle"},
        {"id": 1, "x": 0, "y": 0, "size": 10, "type": "square"}
    ]

    file = tmp_path / "shapes.json"

    with open(file, "w") as f:
        json.dump(data, f)

    shapes = StorageManager.load(file)

    assert len(shapes) == 2
