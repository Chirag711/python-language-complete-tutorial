from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def squared_length(self) -> int:
        return self.x * self.x + self.y * self.y


if __name__ == "__main__":
    print(Point(3, 4).squared_length())
