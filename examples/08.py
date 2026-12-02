if __name__ == "__main__":
    jobs = [(2, "Pear"), (1, "Apple"), (2, "Plum")]
    ordered = sorted(jobs, key=lambda job: job[0])
    print(*(name for _, name in ordered))
