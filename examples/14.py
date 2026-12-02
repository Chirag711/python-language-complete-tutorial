from functools import wraps


def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("calling")
        return function(*args, **kwargs)
    return wrapper


@announce
def double(value: int) -> int:
    return value * 2


if __name__ == "__main__":
    print(double(3), double.__name__)
