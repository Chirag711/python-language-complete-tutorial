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
