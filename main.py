from vector_editor.manager import ShapeManager
from vector_editor.cli import CLI


def main():
    manager = ShapeManager()
    cli = CLI(manager)
    cli.run()


if __name__ == "__main__":
    main()
