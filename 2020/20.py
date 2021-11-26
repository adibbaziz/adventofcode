from pprint import pprint
import numpy as np
import itertools
from functools import reduce
from operator import mul


def load_data():
    with open("data/20.txt", "r") as f:
        data = f.read()

    data = [l.strip() for l in data.split("\n\n") if l]
    data = [l.split("\n") for l in data]

    tiles = {
        int(d[0].replace(":", "").split(" ")[1]): np.array([list(s) for s in d[1:]])
        for d in data
    }

    return tiles


def get_all_flips(tile):
    mirror = np.flip(tile, axis=0)  # Up Down mirror
    return (
        tile,  # 0
        np.rot90(tile),  # 1
        np.rot90(tile, k=2),  # 2
        np.rot90(tile, k=3),  # 3
        mirror,  # 0
        np.rot90(mirror, k=3),  # 1
        np.rot90(mirror, k=2),  # 2
        np.rot90(mirror),  # 3
    )


def get_rotations(tile):
    return (
        tile,
        np.rot90(tile),
        np.rot90(tile, k=2),
        np.rot90(tile, k=3),
    )


def are_adjacent(tile1, tile2):
    return (tile1[:, -1] == tile2[:, 0]).all()


def get_possible_adjacent(t1, tiles):
    out = []
    for t2 in [t for t in tiles.keys() if t != t1]:
        flipped1 = get_rotations(tiles[t1])
        flipped2 = get_all_flips(tiles[t2])
        for f1, f2 in itertools.product(flipped1, flipped2):
            if are_adjacent(f1, f2):
                out.append(t2)
    return out


def get_corners(tiles):
    corners = []
    for t in tiles.keys():
        adj = get_possible_adjacent(t, tiles)
        if len(adj) == 2:
            corners.append(t)
    return corners


def get_relative_position(t1, t2, tiles):
    """
    0 : t2 is right
    1 : t2 is down
    2 : t2 is left
    3 : t2 is up
    """
    flipped1 = get_rotations(tiles[t1])
    flipped2 = get_all_flips(tiles[t2])
    for i, f1 in enumerate(flipped1):
        for f2 in flipped2:
            if are_adjacent(f1, f2):
                return i
    return None


def get_neighbors_with_position(t1, tiles):
    out = []
    for t2 in [t for t in tiles.keys() if t != t1]:
        flipped1 = get_rotations(tiles[t1])
        flipped2 = get_all_flips(tiles[t2])
        for (i, f1), (j, f2) in itertools.product(
            enumerate(flipped1), enumerate(flipped2)
        ):
            if are_adjacent(f1, f2):
                out.append((t2, i, j))
    return out


def get_right(t, orient, neighbors):
    tmp = [(idx, pos, _) for (idx, pos, _) in neighbors[t] if (pos - orient) % 4 == 0]
    if tmp:
        return tmp[0][0], None, tmp[0][2]
    else:
        return None


def get_bottom(t, orient, neighbors):
    tmp = [(idx, pos, _) for (idx, pos, _) in neighbors[t] if (pos - orient) % 4 == 1]
    if tmp:
        return tmp[0][0], None, tmp[0][2] + 3
    else:
        return None


def get_line(t1, neighbors, step_func, start_orient=0):
    row = []
    nxt = t1
    orient = start_orient
    # print(nxt, orient)
    while True:
        row.append((nxt, orient))
        right = step_func(nxt, orient, neighbors)
        if right is None:
            break
        else:
            nxt, _, orient = right
            # print(nxt, orient)
    return row


def get_grid_layout(tiles):
    neighbors = {}
    for t in tiles.keys():
        neighbors[t] = get_neighbors_with_position(t, tiles)

    # Upper left corner:
    corners = {k: v for k, v in neighbors.items() if len(v) == 2}
    upper_left = [
        k
        for k, v in corners.items()
        if 0 in [u[1] for u in v] and 1 in [u[1] for u in v]
    ][0]

    grid = []
    first_col = get_line(upper_left, neighbors, get_bottom)
    for c in first_col:
        current_row = get_line(c[0], neighbors, get_right, c[1])
        if len(current_row) < 12:  # hack
            current_row = get_line(c[0], neighbors, get_right, c[1] + 2)
        grid.append([l[0] for l in current_row])

    return grid


def build_grid(grid, tiles):
    first_col = [row[0] for row in grid]
    full_first_col = [tiles[grid[0][0]]]
    for i in range(1, 12):
        flipped1 = get_rotations(tiles[first_col[i - 1]])
        flipped2 = get_all_flips(tiles[first_col[i]])
        for f1, f2 in itertools.product(flipped1, flipped2):
            if are_adjacent(f1, f2):
                full_first_col.append(f2)
                break

    full_grid = []
    for i in range(12):
        row = grid[i]
        full_row = [tiles[row[0]]]
        for j in range(1, 12):
            flipped1 = get_rotations(tiles[first_col[j - 1]])
            flipped2 = get_all_flips(tiles[first_col[j]])
            for f1, f2 in itertools.product(flipped1, flipped2):
                if are_adjacent(f1, f2):
                    full_row.append(f2)
                    break

        full_grid.append(full_row)
    return full_grid


def trim_array(arr):
    return arr[1:-1, 1:-1]


def concatenate_tiles(full_grid):
    grid = []
    for row in full_grid:
        grid.append(np.vstack([trim_array(arr) for arr in row]))
    return np.hstack(grid)


def count_monster(final, monster):
    count = 0
    for row in range(final.shape[0] - monster.shape[0] + 1):
        for col in range(final.shape[1] - monster.shape[1] + 1):
            check_image = final[
                row : row + monster.shape[0], col : col + monster.shape[1]
            ]
            if np.all(check_image[np.where(monster == "#")] == "#"):
                count += 1
    return count


if __name__ == "__main__":

    tiles = load_data()

    # Task 1:
    print("corners:", get_corners(tiles))
    # print("Corners multiplication: ", reduce(mul, get_corners(tiles)))

    # Task 2
    grid = get_grid_layout(tiles)

    # pprint(grid)

    full_grid = build_grid(grid, tiles)
    final = concatenate_tiles(full_grid)
    print(final.shape)

    sea_monster = np.array(
        [
            list("                  # "),
            list("#    ##    ##    ###"),
            list(" #  #  #  #  #  #   "),
        ]
    )

    all_flips = get_all_flips(final)
    for f in all_flips:
        count = count_monster(f, sea_monster)
        if count > 0:
            break
    print("Number of monsters:", count)

    answer_2 = (f == "#").sum() - count * (sea_monster == "#").sum()
    print("Number of # outside of sea monsters:", answer_2)


