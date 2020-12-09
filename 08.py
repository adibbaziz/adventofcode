def load_data():
    with open("data/08.txt", "r") as f:
        data = [l.strip().split(" ") for l in f.readlines()]

    data = [(i, int(n)) for (i, n) in data]

    return data


def execute(instructions):
    marked = []
    current = 0
    accumulator = 0
    while current not in marked and current < len(instructions):
        inst, n = instructions[current]
        marked.append(current)
        if inst == "nop":
            current += 1
        elif inst == "jmp":
            current += n
        elif inst == "acc":
            accumulator += n
            current += 1
    return accumulator, current


def change_one(instructions, idx):
    new = [i for i in instructions]
    if new[idx][0] == "jmp":
        new[idx] = ("nop", new[idx][1])
        return new
    elif new[idx][0] == "nop":
        new[idx] = ("nop", new[idx][1])
        return new
    else:
        return new


def find_correction(instructions):
    for idx in range(len(instructions)):
        acc, end = execute(change_one(instructions, idx))
        if end == len(instructions):
            break
    return acc


if __name__ == "__main__":
    instructions = load_data()

    # Part 1
    print("Value of accumulator before loop:", execute(instructions)[0])

    # Part 2
    print("Value of accumulator after fix:", find_correction(instructions))
