# 13 · Type hints, protocols, and testable boundaries


Expose structural requirements without enforcing a particular concrete class.

## How it works

Type annotations support readers and optional static checkers, and Python does not enforce ordinary annotations at runtime. A `Protocol` describes methods or attributes an object needs to provide. This supports structural typing and test doubles.

Use `Sequence[T]` when you need indexing and length, and `Iterable[T]` when traversal is enough. Narrow unions with control flow such as `value is not None`. Runtime boundaries receiving untrusted data still need actual validation.

## Run the example

[Source file](../examples/13.py)

```sh
python examples/13.py
```


```python
from typing import Protocol


class Clock(Protocol):
    def now(self) -> int: ...


class FixedClock:
    def now(self) -> int:
        return 7


def label(clock: Clock) -> str:
    return f"time={clock.now()}"


if __name__ == "__main__":
    print(label(FixedClock()))
```


### Expected output

```text
time=7
```


## Trace the result

`Clock` accepts anything with the specified `now` method. The supplied object returns 7, so the formatted label contains that value.

## A mistake to debug

A type hint for a nested structure does not check data loaded from JSON. Validate the shape and value constraints before use.

## Try it

Inject a fake clock that returns a sequence of values and test a caller that measures elapsed time.

[Practice problem P13](../practice/questions.md#p13)
