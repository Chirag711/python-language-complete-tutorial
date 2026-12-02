# 17 · Testing, debugging, and profiling


Verify contracts, isolate failures, and measure before optimizing.

## How it works

Test empty input, singleton input, duplicates, malformed data, and relevant limit values. Include an expected result independent of the implementation. `unittest` provides assertions and discovery without third-party dependencies. For an interactive debugger use `breakpoint()` or `python -m pdb`.

Compare workloads with `timeit`, inspect function costs with `cProfile`, and distinguish execution time from memory use. An algorithm that rescans a list inside a loop can improve with a set, but choose the structure based on the real workload and its guarantees.

## Run the example

[Source file](../examples/17.py)

```sh
python examples/17.py
```


```python
from unittest import TestCase


def nonnegative_count(values: list[int]) -> int:
    return sum(value >= 0 for value in values)


if __name__ == "__main__":
    check = TestCase()
    check.assertEqual(nonnegative_count([]), 0)
    check.assertEqual(nonnegative_count([-1, 0, 2, 2]), 3)
    print("checks passed")
```


### Expected output

```text
checks passed
```


## Trace the result

The checker exercises zero, negative inputs, and repeated values. It reports success only after the assertions pass.

## A mistake to debug

The `-O` interpreter flag removes ordinary `assert` statements. Keep user input validation in normal code and use test-framework assertions for a durable test suite.

## Try it

Add a naive reference function and compare many small inputs against the optimized implementation.

[Practice problem P17](../practice/questions.md#p17)
