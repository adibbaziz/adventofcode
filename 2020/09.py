import itertools


def load_data():
    with open("data/09.txt", "r") as f:
        data = [int(l) for l in f.readlines()]
    return data


def is_valid(idx, data):
    sums = [sum(list(e)) for e in itertools.combinations(data[idx-25:idx], 2)]
    return data[idx] in sums


def find_non_valid(data):
    for i in range(25, len(data)):
        if not is_valid(i, data):
            return data[i]


def find_weakness(data, target=25918798):
    for w in range(2, len(data)):
        for i in range(len(data)):
            s = sum(data[i:i+w])
            if s == target:
                return min(data[i:i+w]) + max(data[i:i+w])

if __name__ == "__main__":
    data = load_data()

    # Task 1
    print("First non valid number:", find_non_valid(data))

    # Task 2
    print("Encryption weakness:", find_weakness(data))
    