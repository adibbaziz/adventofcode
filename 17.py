import numpy as np
from dataclasses import dataclass
import itertools
import copy


@dataclass
class Vector:
    x: int
    y: int
    z: int

    def __iter__(self):
        return iter([self.x, self.y, self.z])


def load_data():
    with open("data/17.txt", "r") as f:
        data = [l.strip() for l in f.readlines()]
    data = np.array([[c for c in l] for l in data])

    out = np.array([[["."] * 3] * 8] * 8)
    out[:, :, 1] = data

    return out


def count_adjacent(data, v):
    neighbors = []

    for p, q, r in itertools.product(*[range(-1, 2)] * 3):
        neighbors.append(
            (
                min(data.shape[0] - 1, max(0, v.x + p)),
                min(data.shape[1] - 1, max(0, v.y + q)),
                min(data.shape[2] - 1, max(0, v.z + r)),
            )
        )
    neighbors = set(neighbors)
    neighbors.remove((v.x, v.y, v.z))

    neighbors_values = [data[i, j, k] for (i, j, k) in neighbors]

    return sum(n == "#" for n in neighbors_values)


def one_step(grid):
    grid = np.pad(grid, (1, 1), constant_values=".")
    out = copy.deepcopy(grid)

    for x, y, z in itertools.product(
        range(out.shape[0]), range(out.shape[1]), range(out.shape[2])
    ):
        v = Vector(x, y, z)
        if count_adjacent(grid, v) == 3 and grid[x, y, z] == ".":
            out[x, y, z] = "#"
        elif count_adjacent(grid, v) not in [2, 3] and grid[x, y, z] == "#":
            out[x, y, z] = "."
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

    # Task 1:
    final_grid = apply_n_step(data, 6)
    print("Number of active states:", (final_grid == "#").sum())
