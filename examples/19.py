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
