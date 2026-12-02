# 19 · Structured data and runtime validation


Parse JSON at a boundary and validate shape separately from syntax.

## How it works

`json.loads` parses JSON text into ordinary Python objects. A successfully parsed object might have an unexpected shape or inappropriate field values. Validate the root shape, required keys, field types, and domain ranges before constructing domain objects.

JSON booleans become Python `True` or `False`. Because `bool` subclasses `int`, an `isinstance(value, int)` check accepts them. Use `type(value) is int` when your data contract distinguishes a numeric quantity from a Boolean. Consider field and document size limits for production inputs.

## Run the example

[Source file](../examples/19.py)

```sh
python examples/19.py
```


```python
import json


def parse_quantity(text: str) -> int:
    record = json.loads(text)
    if not isinstance(record, dict) or set(record) != {"quantity"}:
        raise ValueError("expected exactly one quantity field")
    value = record["quantity"]
    if type(value) is not int or not 0 <= value <= 1000:
        raise ValueError("expected an integer quantity from 0 through 1000")
    return value


if __name__ == "__main__":
    print(parse_quantity('{"quantity": 12}'))
```


### Expected output

```text
12
```


## Trace the result

The parsed dictionary has exactly the expected key and an integer within the domain. The resulting value is 12. A JSON Boolean in the same field fails the strict type test.

## A mistake to debug

An annotation such as `dict[str, int]` does not convert or validate an already parsed dictionary. Keep the check close to the parsing boundary.

## Try it

Test a Boolean, extra key, float, empty object, and an array before accepting a record.

[Practice problem P09](../practice/questions.md#p09)
