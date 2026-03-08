import pytest
from vector_editor.manager import ShapeManager
from vector_editor.factory import ShapeFactory
import vector_editor.shapes


@pytest.fixture
def manager():
    return ShapeManager(factory=ShapeFactory)


def test_add_point(manager):
    shape = manager.add(["point", "1", "2"])
    assert str(shape) == "0: Point(x=1.0, y=2.0)"
    assert 0 in manager.shapes


def test_add_line(manager):
    shape = manager.add(["line", "0", "0", "5", "5"])
    assert str(shape) == "0: Line(Start:x1=0.0, y1=0.0, End:x2=5.0, y2=5.0)"
    assert 0 in manager.shapes


def test_add_square(manager):
    shape = manager.add(["square", "0", "0", "10"])
    assert str(shape) == "0: Square(x=0.0, y=0.0, size=10.0)"
    assert 0 in manager.shapes


def test_add_circle(manager):
    shape = manager.add(["circle", "0", "0", "5"])
    assert str(shape) == "0: Circle(x=0.0, y=0.0, radius=5.0)"
    assert 0 in manager.shapes


def test_add_triangle(manager):
    shape = manager.add(["triangle", "0", "0", "1", "0", "0", "1"])
    assert str(shape) == "0: Triangle(x1=0.0, y1=0.0,x2=1.0, y2=0.0,x3=0.0, y3=1.0)"
    assert 0 in manager.shapes


def test_add_rectangle(manager):
    shape = manager.add(["rectangle", "0", "0", "1", "0"])
    assert str(shape) == "0: Rectangle(x=0.0, y=0.0,width=1.0, height=0.0)"
    assert 0 in manager.shapes


def test_add_oval(manager):
    shape = manager.add(["oval", "0", "0", "1", "0"])
    assert str(shape) == "0: Oval(x=0.0, y=0.0,radius_x=1.0, radius_y=0.0)"
    assert 0 in manager.shapes


def test_add_invalid_shape(manager):
    result = manager.add(["hexagon", "0", "0"])
    assert result == "Unknown shape"


def test_add_missing_args(manager):
    result = manager.add(["circle", "0"])
    assert "circle expects 3 arguments" in result


def test_delete_shape(manager):
    shape = manager.add(["circle", "0", "0", "5"])
    result = manager.delete([str(shape.id)])
    assert result == f"Shape {shape.id} deleted"
    assert shape.id not in manager.shapes


def test_delete_nonexistent(manager):
    result = manager.delete(["999"])
    assert result == "No shape with id 999"


def test_delete_invalid_id(manager):
    result = manager.delete(["abc"])
    assert result == "Shape id must be an integer"


def test_list_shapes(manager):
    manager.add(["square", "0", "0", "10"])
    shapes = manager.list()
    assert len(shapes) == 1
