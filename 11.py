import itertools
from copy import deepcopy


def load_data():
    with open("data/11.txt", "r") as f:
        data = [[s for s in l.strip()] for l in f.readlines()]
    return data


def count_adjacent(data, i, j):
    n = len(data)
    m = len(data[0])

    neighbors = []
    for p, q in itertools.product(range(-1, 2), range(-1, 2)):
        neighbors.append((min(n - 1, max(0, i + p)), min(m - 1, max(0, j + q))))
    neighbors = set(neighbors)
    neighbors.remove((i, j))

    neighbors_values = [data[i][j] for (i, j) in neighbors]

    return sum(n == "#" for n in neighbors_values)


def apply_step(data):
    out = [[s for s in l] for l in data]

    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "L" and count_adjacent(data, i, j) == 0:
                out[i][j] = "#"
            elif data[i][j] == "#" and count_adjacent(data, i, j) >= 4:
                out[i][j] = "L"
            else:
                continue

    return out


def count_adjacent_v2(data, i, j):
    n = len(data)
    m = len(data[0])

    neighbors = []
    for p, q in itertools.product(range(-1, 2), range(-1, 2)):
        k = 1
        coord_i = min(n - 1, max(0, i + p * k))
        coord_j = min(m - 1, max(0, j + q * k))
        while data[coord_i][coord_j] == "." and 0 < coord_i < n-1 and 0 < coord_j < m-1:
            k += 1
            coord_i = min(n - 1, max(0, i + p * k))
            coord_j = min(m - 1, max(0, j + q * k))
        neighbors.append((min(n - 1, max(0, i + p)), min(m - 1, max(0, j + q))))
    neighbors = set(neighbors)
    neighbors.remove((i, j))

    neighbors_values = [data[i][j] for (i, j) in neighbors]

    return sum(n == "#" for n in neighbors_values)


def apply_step_v2(data):
    out = [[s for s in l] for l in data]

    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "L" and count_adjacent_v2(data, i, j) == 0:
                out[i][j] = "#"
            elif data[i][j] == "#" and count_adjacent_v2(data, i, j) >= 5:
                out[i][j] = "L"
            else:
                continue

    return out


def converge(data, step_func=apply_step):
    current = deepcopy(data)
    next_step = step_func(data)
    while current != next_step:
        current = next_step
        next_step = deepcopy(step_func(current))
    return next_step


if __name__ == "__main__":

    data = load_data()

    # Task 1
    # final_config = converge(data)
    # seats = sum(c == "#" for c in itertools.chain.from_iterable(final_config))
    # print("Number of seats task 1:", seats)

    # Task 2
    final_config_v2 = converge(data, apply_step_v2)
    seats = sum(c == "#" for c in itertools.chain.from_iterable(final_config_v2))
    print("Number of seats task 2:", seats)
