# 12 · Modules, packages, environments, and imports


Keep imports predictable and make a project reproducible.

## How it works

A module defines a namespace. A package groups modules, often with an `__init__.py`. Run a package entry point with `python -m package` and use the same interpreter to install dependencies with `python -m pip`. `python -m venv .venv` creates an isolated environment for project dependencies.

Imports can execute top-level code. Put network calls, argument parsing, and other entry actions inside a function. Test the importable functions directly. For package distribution, use `pyproject.toml` to describe metadata, supported interpreters, and build tooling.

## Run the example

[Source file](../examples/12.py)

```sh
python examples/12.py
```


```python
from pathlib import Path


def main() -> None:
    print((Path("data") / "sample.txt").name)


if __name__ == "__main__":
    main()
```


### Expected output

```text
sample.txt
```


## Trace the result

The main block prints the last component of a path, which works across the supported desktop operating systems.

## A mistake to debug

Naming your script `json.py` or `typing.py` may shadow the standard library module. Inspect `module.__file__` while debugging imports.

## Try it

Move the main function to one module and calling code to a second module. Confirm importing them produces no output.

[Practice problem P12](../practice/questions.md#p12)
