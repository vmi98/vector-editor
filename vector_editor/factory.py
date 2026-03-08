class ShapeFactory:
    shape_classes = {}

    @classmethod
    def register(cls, shape_type, arg_count):
        def decorator(shape_class):
            cls.shape_classes[shape_type.lower()] = (shape_class, arg_count)
            return shape_class
        return decorator

    @classmethod
    def create(cls, shape_type, args, shape_id):
        shape_type = shape_type.lower()

        if shape_type not in cls.shape_classes:
            raise ValueError("Unknown shape")

        shape_class, arg_count = cls.shape_classes[shape_type]

        if len(args) != arg_count:
            raise ValueError(f"{shape_type} expects {arg_count} arguments")

        return shape_class(*args, shape_id)
