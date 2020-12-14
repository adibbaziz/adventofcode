import itertools


def load_data():
    with open("data/14.txt", "r") as f:
        data = [l.strip() for l in f.readlines()]

    out = []

    for l in data:
        if l.startswith("mask"):
            mask = l.split("=")[-1].strip()
        if l.startswith("mem"):
            key = l.split("[")[-1].split("]")[0].strip()
            value = l.split("=")[-1].strip()
            out.append({"mask": mask, "key": key, "value": value})

    return out


def allocate_memory(memory, mask, key, value):
    binary_value = bin(int(value))[2:].zfill(36)
    after_mask = [
        binary_value[i] if mask[i] == "X" else mask[i] for i in range(len(mask))
    ]
    memory[key] = int("".join(after_mask), 2)
    return memory


def allocate_memory_v2(memory, mask, key, value):
    binary_key = bin(int(key))[2:].zfill(36)
    after_mask = [
        binary_key[i] if mask[i] == "0" else mask[i] for i in range(len(mask))
    ]
    masks = get_masks(after_mask)

    for m in masks:
        memory[int(m, 2)] = int(value)
    return memory


def get_masks(after_mask):
    nb_x = sum(c == "X" for c in after_mask)
    masks = []
    for config in itertools.product(*[range(2)] * nb_x):
        current = []
        i = 0
        for c in after_mask:
            if c == "X":
                current.append(str(config[i]))
                i += 1
            else:
                current.append(c)
        masks.append("".join(current))

    return masks


if __name__ == "__main__":
    data = load_data()

    # Task 1
    memory = {}
    for r in data:
        memory = allocate_memory(memory, **r)
    print("Sum of values in memory:", sum(memory.values()))

    # Task 2
    memory = {}
    for r in data:
        memory = allocate_memory_v2(memory, **r)
    print("Sum of values in memory:", sum(memory.values()))
