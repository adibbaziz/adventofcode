import collections

datafile = __file__.split("/")[-1].replace(".py", ".txt")
with open(f"2026/data/{datafile}", "r") as f:
    data = f.read()

waypoints = "roygbv"

def dist(src: str, dest: str) -> int:
    if src == dest: return len(waypoints)
    d = (waypoints.find(dest) - waypoints.find(src) + len(waypoints)) % len(waypoints)
    return d

def puzzle1(program: str):
    distance = 0

    prev = "r"
    for current in program:
        distance += dist(prev, current)
        prev = current
    
    return distance

def puzzle2(program: str):
    freq = collections.Counter(program)

    distance = 6 * (len(program) - len(freq))

    unique = "r" + "".join(c for c in waypoints[:0:-1] if c in freq)
    distance += puzzle1(unique)

    return distance

if __name__ == "__main__":
    print(puzzle1(data))
    print(puzzle2(data))

