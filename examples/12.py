from pathlib import Path


def main() -> None:
    print((Path("data") / "sample.txt").name)


if __name__ == "__main__":
    main()
