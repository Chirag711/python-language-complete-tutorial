if __name__ == "__main__":
    text = "A\u00e9"
    encoded = text.encode("utf-8")
    print(len(text), len(encoded))
