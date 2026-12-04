import itertools
from typing import Iterable

colors = "roygbv"

def puzzle1(barcodes: list[str]):
    def match(s: str, pattern: Iterable[str]):
        it = itertools.cycle(pattern)
        for c in s:
            d = next(it)
            if c != "?" and c != d:
                return False
        return True

        
    def solve(s: str):
        for l in range(1, len(s)):
            for candidate in itertools.product(colors, repeat=l):
                if match(s, candidate):
                    return l
        return len(s)

    return sum(solve(s) for s in barcodes)

def puzzle2(s: str):
    def solve(s: str, l: int):
        pattern: list[str | None] = [None] * l
        for i, c in enumerate(s):
            if s[i] == "?":
                continue

            if pattern[i % l] is None:
                pattern[i % l] = c
                continue

            if s[i] != pattern[i % l]:
                return False

        return True

    for l in range(1, len(s)):
        if solve(s, l):
            return l

    return len(s)


if __name__ == "__main__":
    datafile = __file__.split("/")[-1].replace(".py", ".txt")
    with open(f"2026/data/{datafile}", "r") as f:
        data = f.read()

    print(puzzle1(data.splitlines()))
    print(puzzle2(data.replace("\n", "")))
