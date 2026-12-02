from typing import Protocol


class Clock(Protocol):
    def now(self) -> int: ...


class FixedClock:
    def now(self) -> int:
        return 7


def label(clock: Clock) -> str:
    return f"time={clock.now()}"


if __name__ == "__main__":
    print(label(FixedClock()))
