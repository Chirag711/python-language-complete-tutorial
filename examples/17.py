from unittest import TestCase


def nonnegative_count(values: list[int]) -> int:
    return sum(value >= 0 for value in values)


if __name__ == "__main__":
    check = TestCase()
    check.assertEqual(nonnegative_count([]), 0)
    check.assertEqual(nonnegative_count([-1, 0, 2, 2]), 3)
    print("checks passed")
