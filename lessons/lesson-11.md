# 11 · Classes, dataclasses, and invariants


Mix small methods with explicit mutability and construction rules.

## How it works

A class defines attributes and behavior. An instance method receives `self`. A dataclass generates common methods from annotated fields. Use `field(default_factory=list)` when each instance needs its own mutable container.

`frozen=True` blocks normal assignment to dataclass attributes, but nested fields can still be mutable. Enforce construction invariants in `__post_init__`, and use composition when a class uses another object's behavior.

## Run the example

[Source file](../examples/11.py)

```sh
python examples/11.py
```


```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def squared_length(self) -> int:
        return self.x * self.x + self.y * self.y


if __name__ == "__main__":
    print(Point(3, 4).squared_length())
```


### Expected output

```text
25
```


## Trace the result

The validated point holds x=3 and y=4. The method multiplies each coordinate by itself and produces 25.

## A mistake to debug

If a frozen dataclass must be a hash key, do not use a mutable equality-relevant field. Choose immutable representations such as tuples where appropriate.

## Try it

Add a method returning a translated point without modifying the original.

[Practice problem P11](../practice/questions.md#p11)
