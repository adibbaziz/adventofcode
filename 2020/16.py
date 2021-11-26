from pprint import pprint


def load_data():
    with open("data/16.txt", "r") as f:
        lines = [l.strip() for l in f.readlines()]

    rules = lines[:20]
    rules = [{"name": r.split(":")[0], "cond": r.split(": ")[1]} for r in rules]
    for r in rules:
        r["cond"] = r["cond"].split(" or ")
        r["cond"] = r["cond"][0].split("-"), r["cond"][1].split("-")
        r["cond"] = list(range(int(r["cond"][0][0]), int(r["cond"][0][1]) + 1)) + list(
            range(int(r["cond"][1][0]), int(r["cond"][1][1]) + 1)
        )

    mine = [int(s) for s in lines[22].split(",")]
    nearby = [[int(s) for s in l.split(",")] for l in lines[25:]]

    return rules, mine, nearby


def error_rate(nearby, rules):
    rate = 0
    for ticket in nearby:
        for n in ticket:
            if not any([n in r["cond"] for r in rules]):
                rate += n
    return rate


def invalid_tickets(nearby, rules):
    idx = []
    for i, ticket in enumerate(nearby):
        for n in ticket:
            if not any([n in r["cond"] for r in rules]):
                idx.append(i)
    return idx


def get_possibilities(valid, rules):
    for r in rules:
        r["pos"] = []
        for i in range(len(mine)):
            if all([ticket[i] in r["cond"] for ticket in valid]):
                r["pos"].append(i)
    return rules

# def get_final_config(rules):
#     max_len = max(len(r["pos"]) for r in rules)
#     while max_len > 1:



if __name__ == "__main__":
    rules, mine, nearby = load_data()

    # Task 1
    print("Error rate for task 1:", error_rate(nearby, rules))

    # Task 2
    invalid = invalid_tickets(nearby, rules)
    valid = [ticket for i, ticket in enumerate(nearby) if i not in invalid]

    rules = get_possibilities(valid, rules)

    pprint([(r["name"], r["pos"]) for r in rules])


