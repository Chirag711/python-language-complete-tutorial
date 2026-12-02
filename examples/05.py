if __name__ == "__main__":
    original = [[1]]
    copy = original[:]
    copy[0].append(2)
    print(original is copy, original)
