class Positive:
    def __set_name__(self, owner, name):
        self.storage_name = "_" + name

    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        return getattr(instance, self.storage_name)

    def __set__(self, instance, value):
        if type(value) is not int or value <= 0:
            raise ValueError("expected a positive integer")
        setattr(instance, self.storage_name, value)


class Box:
    width = Positive()
    height = Positive()

    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height


if __name__ == "__main__":
    shape = Box(4, 7)
    print(shape.width + shape.height)
