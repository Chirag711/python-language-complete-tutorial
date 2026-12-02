def append_value(value: int, output: list[int] | None = None) -> list[int]:
    if output is None:
        output = []
    output.append(value)
    return output


if __name__ == "__main__":
    print(append_value(1), append_value(2))
