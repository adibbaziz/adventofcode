import collections

with open("2026/data/01.txt", "r") as f:
    data = [int(n) for n in f.read().split("\n")]


def puzzle1():
    freq = collections.Counter(data)
    res = 1
    for idx, _ in freq.most_common(3):
        res *= idx
    return res

def puzzle2():
    freq = collections.Counter(data)
    items = sorted(freq.items(), key=lambda x: x[1])
    res = 1
    for idx, _ in items[:3]:
        res *= idx
    return res


if __name__ == "__main__":
    print(puzzle1())
    print(puzzle2())
