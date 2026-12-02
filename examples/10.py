from collections.abc import Iterator


def squares(count: int) -> Iterator[int]:
    for number in range(count):
        yield number * number


if __name__ == "__main__":
    values = squares(3)
    print(next(values), list(values), list(values))
