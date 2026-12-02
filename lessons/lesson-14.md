# 14 · Decorators, closures, and context protocols


Wrap behavior while preserving the underlying function's metadata.

## How it works

A decorator is a callable that transforms a function or class at definition time. A function wrapper can keep the original callable in a closure. `functools.wraps` preserves metadata such as the name and provides `__wrapped__` for tools.

A context manager implements entry and exit around a block. `contextlib.contextmanager` can express this using a generator with one `yield`. Put cleanup in a `finally` block if it must run after a thrown exception.

## Run the example

[Source file](../examples/14.py)

```sh
python examples/14.py
```


```python
from functools import wraps


def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("calling")
        return function(*args, **kwargs)
    return wrapper


@announce
def double(value: int) -> int:
    return value * 2


if __name__ == "__main__":
    print(double(3), double.__name__)
```


### Expected output

```text
calling
6 double
```


## Trace the result

The wrapper prints `calling`, delegates to `double`, and returns its result. The original function name remains available.

## A mistake to debug

A wrapper that ignores keyword arguments or forgets to return the result changes the call contract. Forward both argument kinds and return what the original returns.

## Try it

Add a decorator that measures duration with `time.perf_counter`, including calls that raise.

[Practice problem P16](../practice/questions.md#p16)
