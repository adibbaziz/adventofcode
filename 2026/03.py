
def is_square(grid: list[str], i: int, j: int, size: int):
    return (grid[i][j] == grid[i + size][j] == grid[i][j + size] == grid[i + size][j + size] == "#")

def is_tilted_square(grid: list[str], i: int, j: int, dx: int, dy: int):
    return (
        grid[i][j] ==
        grid[i + dx][j + dy] ==
        grid[i + dx + dy][j + dy - dx] ==
        grid[i + dy][j - dx] == "#"
    )

def puzzle1(grid: list[str]):
    H = len(grid)
    W = len(grid[0])
    count = 0

    max_size = min(H, W)

    for size in range(1, max_size):
        for i in range(H - size):
            for j in range(W - size):
                count += is_square(grid, i, j, size)

    return count

def puzzle2(grid: list[str]):
    H = len(grid)
    W = len(grid[0])
    count = 0

    max_size = min(H, W)

    for dx in range(1, max_size):
        for dy in range(max_size - dx):
            for i in range(H - dx - dy):
                for j in range(dx, W - dy):
                    count += is_tilted_square(grid, i, j, dx, dy)

    return count


if __name__ == "__main__":
    datafile = __file__.split("/")[-1].replace(".py", ".txt")
    with open(f"2026/data/{datafile}", "r") as f:
        data = f.read()

    grid = data.splitlines()

    print(puzzle1(grid))
    print(puzzle2(grid))
