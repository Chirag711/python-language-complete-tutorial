from io import StringIO


if __name__ == "__main__":
    with StringIO("one\ntwo\n") as stream:
        print(sum(1 for _ in stream))
