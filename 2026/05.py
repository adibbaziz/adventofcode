import collections
import itertools

from typing import Sequence, NamedTuple, Deque


def operation(num: int, b: str):
    b = b[1:-1]
    
    if b[0] == "*":
        num *= int(b[1:])
    elif b[0] == "/":
        num //= int(b[1:])
    elif "->" in b:
        src, dst = b.split("->")
        num = int(str(num).replace(src, dst))
    elif b == "bksp":
        num //= 10
    elif b == "oct":
        num = int(oct(num)[2:])
    else:
        num = 10 * num + int(b)
    
    return num


def puzzle1(buttons: Sequence[str]):
    nums: set[int] = set()

    for ways in itertools.product(buttons, repeat=3):
        num = 0
        for b in ways:
            num = operation(num, b)
        nums.add(num)

    return sum(nums)

class Node(NamedTuple):
    num: int
    depth: int

def puzzle2(buttons: Sequence[str]):
    nums: set[int] = {0}

    q: Deque[Node] = collections.deque()
    q.append(Node(0, 0))

    while q:
        num, depth = q.popleft()

        for b in buttons:
            new_num = operation(num, b)
            next_num = new_num if new_num < 10_000 else num
            if next_num not in nums:
                nums.add(next_num)
                q.append(Node(next_num, depth + 1))

    return sum(nums)

if __name__ == "__main__":
    data = "[*9] [7] [0->2] [*6] [9] [oct] [bksp] [1->9] [/3]"

    print(puzzle1(data.split(" ")))
    print(puzzle2(data.split(" ")))
