import itertools

with open("data/01.txt", "r") as f:
    data = [int(n) for n in f.read().split("\n")]


def puzzle1():
    for (i, j) in itertools.combinations(data, 2):
        if (i + j) == 2020:
            print(f"{i} + {j} = {i + j}")
            print(f"{i} * {j} = {i * j}")
            break


def puzzle2():
    for (i, j, k) in itertools.combinations(data, 3):
        if (i + j + k) == 2020:
            print(f"{i} + {j} + {k} = {i + j + k}")
            print(f"{i} * {j} * {k} = {i * j * k}")
            break


if __name__ == "__main__":
    puzzle1()
    print("------------")
    puzzle2()
