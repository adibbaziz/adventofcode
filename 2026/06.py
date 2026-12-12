import itertools
import collections
from typing import NewType, Sequence, NamedTuple, Deque, Iterator

Cell = NewType("Cell", str)

def puzzle1(graph: dict[Cell, set[Cell]]):
    n = len(graph)
    degree = {cell: len(graph[cell]) for cell in graph}

    visited: set[Cell] = set([cell for cell in degree if degree[cell] == 2])
    queue = collections.deque(visited)
    
    while queue:
        u = queue.popleft()
        if len(visited) == n - 1:
            return u

        visited.add(u)

        for v in graph[u]:
            if v in visited: continue
            degree[v] -= 1
            if degree[v] == 2:
                queue.append(v)


    raise ValueError("Grid is not a square with a center")

def go_right(start: Cell) -> Iterator[Cell]:
    yield start
    prev = start
    curr = next(iter(graph[start]))

    while True:
        yield curr
        if len(graph[curr]) == 2:
            break
        nxt = next(v for v in graph[curr] if v != prev and len(graph[v]) <= 3)
        prev, curr = curr, nxt


def _go_right(graph: dict[Cell, set[Cell]], start: Cell) -> Iterator[Cell]:
    yield start
    prev = start
    curr = next(iter(graph[start]))

    while True:
        yield curr
        if len(graph[curr]) == 2:
            break
        nxt = next(v for v in graph[curr] if v != prev and len(graph[v]) <= 3)
        prev, curr = curr, nxt

def puzzle2(graph: dict[Cell, set[Cell]]):
    degree = {cell: len(graph[cell]) for cell in graph}
    corners = [cell for cell in graph if degree[cell] == 2]

    # Build grid
    row = list(_go_right(graph, corners[0]))
    coord = {cell: (0, c) for c, cell in enumerate(row)}
    r = 0
    while True:
        next_row = [v for u in row for v in graph[u] if v not in coord]
        if not next_row:
            break
        r += 1
        for c, cell in enumerate(next_row):
            coord[cell] = (r, c)
        row = next_row


    # Find the right orientation
    p1 = coord[Cell("1")]
    p2 = coord[Cell("2")]
    p3 = coord[Cell("3")]
    p2026 = coord[Cell("2026")]

    v12 = (p2[0] - p1[0], p2[1] - p1[1])
    v13 = (p3[0] - p1[0], p3[1] - p1[1])
    v1_target = (p2026[0] - p1[0], p2026[1] - p1[1])

    def apply_symmetry(p: tuple[int, int], sr: int, sc: int, swap: bool) -> tuple[int, int]:
        r, c = (p[1], p[0]) if swap else p
        return (sr * r, sc * c)

    for sr, sc, swap in itertools.product((1, -1), (1, -1), (False, True)):
        if (
            apply_symmetry(v12, sr, sc, swap) == (-18, 29)
            and apply_symmetry(v13, sr, sc, swap) == (9, 5)
        ):
            dr, dc = apply_symmetry(v1_target, sr, sc, swap)
            return f"{47 + dr},{30 + dc}"

    raise ValueError("No valid orientation found")


def build_graph(lines: Sequence[str]):
    graph: dict[Cell, set[Cell]] = collections.defaultdict(set)

    for line in lines:
        u, neighbors = line.split("-")
        for v in neighbors.split(","):
            graph[Cell(u)].add(Cell(v))
            graph[Cell(v)].add(Cell(u))
    return graph

if __name__ == "__main__":
    datafile = __file__.split("/")[-1].replace(".py", ".txt")
    with open(f"2026/data/{datafile}", "r") as f:
        data = f.read()

    graph = build_graph(data.splitlines())

    print(puzzle1(graph))
    print(puzzle2(graph))
