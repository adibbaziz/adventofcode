from pprint import pprint
import itertools


def load_data():
    with open("data/19.txt", "r") as f:
        rules, msgs = f.read().split("\n\n")

    rules = [l.strip() for l in rules.split("\n")]
    rules = {r.split(": ")[0]: r.split(": ")[1].replace('"', "") for r in rules}
    rules = {int(k): [i.split(" ") for i in v.split(" | ")] for k, v in rules.items()}
    rules = {
        k: [[i if i in ["a", "b"] else int(i) for i in u] for u in v]
        for k, v in rules.items()
    }

    msgs = [l.strip() for l in msgs.split("\n")]
    msgs = [l for l in msgs if l]

    return rules, msgs


def get_paths(config):
    if config[0] in [["a"], ["b"]]:
        return config[0]
    if len(config) == 1:  # there are no |
        seq = []
        for n in config[0]:
            out = get_paths(rules[n])
            seq.append(out)
        tmp = ["".join(s) for s in itertools.product(*seq)]
        return tmp
    else:
        sequences = []
        for conf in config:  # case: 33 117 | 33 33
            out = get_paths([conf])
            sequences.extend(out)
        return sequences


def is_valid(msg):
    i = 0
    count_pattern_8 = 0
    while i < len(msg):
        if msg[i : i + 8] in messages_8:
            i += 8
            count_pattern_8 += 1
        else:
            break

    count_pattern_31 = 0
    while i < len(msg):
        if msg[i : i + 8] in messages_31:
            i += 8
            count_pattern_31 += 1
        else:
            break

    return (
        count_pattern_8 > 1
        and count_pattern_31 > 0
        and count_pattern_8 > count_pattern_31
        and i == len(msg)
    )


if __name__ == "__main__":
    rules, msgs = load_data()

    # Task 1:
    start = 0
    admissible_values = get_paths(rules[start])
    nb_valid = len(set(admissible_values).intersection(msgs))
    print("Number of valid messages for rule 0:", nb_valid)

    # Task 2:
    messages_8 = get_paths(rules[8])  # All are length 8
    messages_42 = get_paths(rules[42])  # is equal to messages_8
    messages_31 = get_paths(rules[31])  # All are length 8
    """
    8: 42 | 42 8
    11: 42 31 | 42 11 31

    matching pattern is : N*msg_8 + M*msg_42 + M*msg_31
    """

    nb_valid_2 = sum([int(is_valid(m)) for m in msgs])
    print("Number of valid messages with loops:", nb_valid_2)
