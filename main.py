from vector_editor.manager import ShapeManager
from vector_editor.storage import StorageManager
from vector_editor.factory import ShapeFactory
from vector_editor.cli import CLI
import vector_editor.shapes


def main():
    manager = ShapeManager(factory=ShapeFactory, storage=StorageManager)
    cli = CLI(manager)
    cli.run()


if __name__ == "__main__":
    main()
