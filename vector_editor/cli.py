class CLI:
    def __init__(self, manager):
        self.manager = manager
        self.commands = {
            "create": self.create,
            "list": self.list,
            "delete": self.delete,
            "exit": self.exit,
            "save": self.save,
            "load": self.load
        }

    def run(self):
        while True:
            command = input("> ").strip().split()

            if not command:
                continue

            cmd = command[0]
            args = command[1:]

            handler = self.commands.get(cmd.lower())

            if handler is None:
                print("Unknown command")
                continue
            try:
                handler(args)
            except Exception as e:
                print(e)

    def create(self, args):
        shape_created = self.manager.add(args)
        print(shape_created)

    def list(self, args=None):
        shapes = self.manager.list()
        if not shapes:
            print("No shapes")
            return None

        for shape in shapes.values():
            print(shape)

    def delete(self, args):
        print(self.manager.delete(args))

    def exit(self, args=None):
        raise SystemExit

    def save(self, args):
        print(self.manager.save(args))

    def load(self, args):
        print(self.manager.load(args))
