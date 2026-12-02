# 03 · Conditions, loops, and invariants


Use short-circuit guards, bounded ranges, and state-driven iteration.

## How it works

`if` and `elif` test Boolean expressions in order. `and` and `or` short-circuit and return an operand. `for` consumes an iterable. `range` excludes its upper bound. `while` continues only while its condition holds, and `break` exits the current loop.

In trial division the absence of factors smaller than the current candidate is the loop invariant. `math.isqrt` returns a nonnegative integer floor of the square root without converting to a float.

## Run the example

[Source file](../examples/03.py)

```sh
python examples/03.py
```


```python
from math import isqrt


def prime(number: int) -> bool:
    if number < 2:
        return False
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True


if __name__ == "__main__":
    print(prime(9), prime(11))
```


### Expected output

```text
False True
```


## Trace the result

For 9, candidate 2 fails and 3 succeeds. For 11, candidates 2 and 3 leave nonzero remainders so it is prime.

## A mistake to debug

An upper bound of `isqrt(n)` in `range` excludes the square root itself. Perfect squares make this off-by-one error visible.

## Try it

Trace 2, 25, and 29 and predict exactly which divisors will be tested.

[Practice problem P03](../practice/questions.md#p03)
