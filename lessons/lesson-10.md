# 10 · Iteration, generators, and lazy pipelines


Distinguish a reusable iterable from a one-pass iterator.

## How it works

`iter(value)` requests an iterator, and `next(iterator)` advances it until `StopIteration`. A for loop uses this protocol automatically. A generator function suspends at `yield` while keeping its local state, letting the caller request one result at a time.

Lazy pipelines can process a large input with bounded extra memory, but the work occurs only when items are consumed. A generator is one-pass, so return a fresh generator or materialize once when multiple independent traversals are needed.

## Run the example

[Source file](../examples/10.py)

```sh
python examples/10.py
```


```python
from collections.abc import Iterator


def squares(count: int) -> Iterator[int]:
    for number in range(count):
        yield number * number


if __name__ == "__main__":
    values = squares(3)
    print(next(values), list(values), list(values))
```


### Expected output

```text
0 [1, 4] []
```


## Trace the result

The first `next` yields 0. The subsequent list consumes 1 and 4. A final list sees an already exhausted generator.

## A mistake to debug

Printing a generator object does not show its upcoming values. Consuming it for logging changes what a later operation sees.

## Try it

Write a generator that yields overlapping adjacent pairs without loading its whole input.

[Practice problem P10](../practice/questions.md#p10)
