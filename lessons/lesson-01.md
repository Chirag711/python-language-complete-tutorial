# 01 · First script and the Python execution model


Run a script, understand imports, and identify its entry point.

## How it works

Python code runs through an interpreter. CPython compiles source to bytecode and runs that bytecode in its virtual machine. A `.py` file can be executed directly as a script or imported as a module. Import runs its top-level statements the first time in a process under that module name.

The `if __name__ == '__main__':` guard calls program entry code when executed as a script and keeps importing the file useful for tests. Python uses indentation to define blocks. Prefer consistent four-space indentation.

## Run the example

[Source file](../examples/01.py)

```sh
python examples/01.py
```


```python
def main() -> None:
    print("Hello, Python!")


if __name__ == "__main__":
    main()
```


### Expected output

```text
Hello, Python!
```


## Trace the result

The guard is true during script execution. `main()` calls `print`, which displays the string and a newline.

## A mistake to debug

A virtual environment changes which interpreter and libraries a terminal uses. Verify executable selection with `python -c "import sys; print(sys.executable)"`.

## Try it

Move a helper function above the guard and call it from `main`.

[Practice problem P01](../practice/questions.md#p01)
