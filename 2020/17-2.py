import numpy as np
from dataclasses import dataclass
import itertools
import copy


@dataclass
class Vector:
    x: int
    y: int
    z: int
    w: int

    def __iter__(self):
        return iter([self.x, self.y, self.z, self.w])


def load_data():
    with open("data/17.txt", "r") as f:
        data = [l.strip() for l in f.readlines()]
    data = np.array([[c for c in l] for l in data])

    out = np.array([[[["."]] * 3] * 8] * 8)
    out[:, :, 1, 0] = data

    return out


def count_adjacent(data, v):
    neighbors = []

    for p, q, r, s in itertools.product(*[range(-1, 2)] * 4):
        neighbors.append(
            (
                min(data.shape[0] - 1, max(0, v.x + p)),
                min(data.shape[1] - 1, max(0, v.y + q)),
                min(data.shape[2] - 1, max(0, v.z + r)),
                min(data.shape[3] - 1, max(0, v.w + s)),
            )
        )
    neighbors = set(neighbors)
    neighbors.remove((v.x, v.y, v.z, v.w))

    neighbors_values = [data[i, j, k, l] for (i, j, k, l) in neighbors]

    return sum(n == "#" for n in neighbors_values)


def one_step(grid):
    grid = np.pad(grid, (1, 1), constant_values=".")
    out = copy.deepcopy(grid)

    for x, y, z, w in itertools.product(
        range(out.shape[0]),
        range(out.shape[1]),
        range(out.shape[2]),
        range(out.shape[3]),
    ):
        v = Vector(x, y, z, w)
        if count_adjacent(grid, v) == 3 and grid[x, y, z, w] == ".":
            out[x, y, z, w] = "#"
        elif count_adjacent(grid, v) not in [2, 3] and grid[x, y, z, w] == "#":
            out[x, y, z, w] = "."
        else:
            continue

    return out


def apply_n_step(grid, n):
    current = copy.deepcopy(grid)
    next_step = one_step(current)
    for _ in range(n - 1):
        current = next_step
        next_step = copy.deepcopy(one_step(current))
    return next_step


if __name__ == "__main__":
    data = load_data()

    # Task 2:
    final_grid = apply_n_step(data, 6)
    print("Number of active states:", (final_grid == "#").sum())
