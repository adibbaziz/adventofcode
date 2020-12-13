from collections import Counter
from pprint import pprint


def load_data():
    with open("data/10.txt", "r") as f:
        data = [int(l) for l in f.readlines()]
    return data


def count(i):
    """count paths between i and i + 3"""
    pass


if __name__ == "__main__":
    adapters = load_data()

    sorted_adapters = sorted(adapters)
    diff = [
        sorted_adapters[i + 1] - sorted_adapters[i] for i in range(len(adapters) - 1)
    ]
    hist = Counter(diff)

    # Task 1
    print("Answer:", (hist[1] + 1) * (hist[3] + 1))

    # Task 2
    sorted_adapters.append(sorted_adapters[-1] + 3)
    arrange = [1] + [0] * sorted_adapters[-1]
    for i in sorted_adapters:
        arrange[i] = arrange[i - 3] + arrange[i - 2] + arrange[i - 1]

    print("Number of arrangements", arrange[-1])
