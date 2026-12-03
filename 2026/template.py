

def puzzle1():
    return

def puzzle2():
    return

if __name__ == "__main__":
    datafile = __file__.split("/")[-1].replace(".py", ".txt")
    with open(f"2026/data/{datafile}", "r") as f:
        data = f.read()

    print(puzzle1())
    print(puzzle2())
