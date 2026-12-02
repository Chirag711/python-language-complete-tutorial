# 09 · Exceptions, context managers, and files


Handle failures at the appropriate boundary and close resources deterministically.

## How it works

Use `try` for operations that can fail, `except` for recoverable expected exceptions, and `finally` for an unconditional cleanup action. `with` runs a context manager's exit logic even after an exception. Open text files with an explicit encoding.

Iterate over a file to stream one line at a time. A robust parser reports line context when a record is invalid and chooses whether partial data is acceptable. Catch specific exceptions so programming mistakes still surface during development.

## Run the example

[Source file](../examples/09.py)

```sh
python examples/09.py
```


```python
from io import StringIO


if __name__ == "__main__":
    with StringIO("one\ntwo\n") as stream:
        print(sum(1 for _ in stream))
```


### Expected output

```text
2
```


## Trace the result

The context manager owns a text stream in memory. Iteration yields two lines. The file is closed when the scope ends.

## A mistake to debug

Calling `.strip()` removes both leading and trailing whitespace. If the grammar only permits removing the record delimiter, use targeted removal instead.

## Try it

Use `Path.open(encoding='utf-8')` instead of the memory stream and test an empty file.

[Practice problem P09](../practice/questions.md#p09)
