# 18 · Descriptors and attribute lookup


Follow how reusable descriptors intercept reads and writes.

## How it works

A descriptor is a class attribute whose value supplies methods such as `__get__`, `__set__`, or `__delete__`. Properties and bound methods use this machinery. A descriptor defining `__set__` or `__delete__` is a data descriptor and normally takes precedence over the instance dictionary for the same attribute name.

`__set_name__` receives the owning class and attribute name when a class is constructed. Generate a distinct private storage name for each declared descriptor. `__get__` receives `None` for the instance on a class-level read, so it can return the descriptor object itself for introspection.

## Run the example

[Source file](../examples/18.py)

```sh
python examples/18.py
```


```python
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
```


### Expected output

```text
11
```


## Trace the result

Both assignments invoke the same validating descriptor method but use different backing names. The instance stores 4 and 7 separately, and reading both yields total 11.

## A mistake to debug

A descriptor that stores the value on `self` shares that value across all owning instances. Store the value on the instance if each record needs its own state.

## Try it

Create two `Box` instances and prove that changing one width does not affect the other.

[Practice problem P11](../practice/questions.md#p11)
