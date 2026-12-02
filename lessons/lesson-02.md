# 02 · Values, names, arithmetic, and truth


Work with dynamic types, exact integers, and explicit conversions.

## How it works

A name refers to an object. Assignment binds the name, and the type lives with its object. Integers have arbitrary precision, constrained by memory. Ordinary floating-point values are finite precision. Use `Decimal` from strings when application rules require decimal arithmetic and explicit rounding.

`/` performs true division. `//` rounds the quotient downward and `%` supplies the associated remainder. Empty containers, zero, `None`, and `False` are commonly false in Boolean contexts. When absence differs from a valid false value, test `value is None`.

## Run the example

[Source file](../examples/02.py)

```sh
python examples/02.py
```


```python
def main() -> None:
    total, portions = -7, 2
    print(total // portions, total % portions, total / portions)


if __name__ == "__main__":
    main()
```


### Expected output

```text
-4 1 -3.5
```


## Trace the result

For -7 and 2, floor division gives -4 and the remainder is 1, so `-4*2+1` reconstructs -7. The fractional quotient is -3.5.

## A mistake to debug

`float('0.1')` cannot generally represent the exact decimal value. Construct `Decimal('0.1')` deliberately and choose how to quantize results.

## Try it

Compare `-7 // 2` to `int(-7 / 2)` and explain the different rounding.

[Practice problem P02](../practice/questions.md#p02)
