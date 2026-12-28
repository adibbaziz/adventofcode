import collections
from collections.abc import Sequence
from typing import NewType


Cell = NewType("Cell", str)
Edge = NewType("Edge", tuple[Cell, int, int])

def puzzle1(lines: Sequence[str], target = "SHOVEL"):
    positions: dict[Cell, tuple[int, int]] = {}
    graph: dict[Cell, list[Edge]] = collections.defaultdict(list)
    between: dict[Cell, list[tuple[Cell, Cell, Cell]]] = collections.defaultdict(list)

    for line in lines:
        if "is at" in line:
            cell, pos = line.split(" is at ")
            x, y = map(int, pos.split(","))
            cell = Cell(cell)
            positions[cell] = (x, y)

        elif "from" in line:
            cell, rest = line.split(" is ")
            pos, other = rest.split(" from ")
            dx, dy = map(int, pos.split(","))

            cell = Cell(cell)
            other = Cell(other)

            graph[other].append(Edge((cell, dx, dy)))
            graph[cell].append(Edge((other, -dx, -dy)))

        elif "between" in line:
            cell, rest = line.split(" is between ")
            other1, other2 = rest.split(" and ")

            mid, a, b = Cell(cell), Cell(other1), Cell(other2)

            for u in (mid, a, b):
                between[u].append((mid, a, b))

        else:
            raise ValueError("Unreachable")


    q = collections.deque(positions.keys())

    while q:
        u = q.popleft()
        x, y = positions[u]

        for v, dx, dy in graph[u]:
            if v not in positions:
                positions[v] = (x + dx, y + dy)
                q.append(v)

        for (mid, a, b) in between[u]:
            if mid not in positions and a in positions and b in positions:
                ax, ay = positions[a]
                bx, by = positions[b]
                positions[mid] = ((ax + bx) // 2, (ay + by) // 2)
                q.append(mid)
            elif a not in positions and mid in positions and b in positions:
                mx, my = positions[mid]
                bx, by = positions[b]
                positions[a] = (2 * mx - bx, 2 * my - by)
                q.append(a)
            elif b not in positions and mid in positions and a in positions:
                mx, my = positions[mid]
                ax, ay = positions[a]
                positions[b] = (2 * mx - ax, 2 * my - ay)
                q.append(b)

    print(positions)
    return positions[Cell(target)]

def puzzle2(lines: Sequence[str]):
    return puzzle1(lines, "X")



if __name__ == "__main__":
    datafile = __file__.split("/")[-1].replace(".py", ".txt")
    with open(f"2026/data/{datafile}", "r") as f:
        data = f.read()

    print(puzzle1(data.splitlines()))
    print(puzzle2(data.splitlines()))
