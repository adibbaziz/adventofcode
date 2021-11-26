import itertools


def load_data():
    with open("data/21.txt", "r") as f:
        data = [l.strip() for l in f.readlines()]

    food = [
        (
            l.split(" (")[0].split(" "),
            l.replace("contains ", "").split("(")[1].split(")")[0].split(", "),
        )
        for l in data
    ]

    return food


def english_to_rubish(food):
    translate = {}

    for f in food:
        for ing in f[1]:
            if ing not in translate:
                translate[ing] = set(f[0])
            else:
                translate[ing] = set(f[0]).intersection(translate[ing])
    return translate



def count_non_allergens(food, possible_allergens):
    count = 0
    for f in food:
        for ing in f[0]:
            if ing not in possible_allergens:
                count += 1
    return count


def assign(translate):
    out = {}
    while len(out) < 8:
        tmp = [(k, v) for k, v in translate.items() if len(v) == 1]
        if len(tmp):
            k, v = tmp[0]
            v = list(v)[0]
            out[k] = v
            translate.pop(k)
        for k in translate:
            if v in translate[k]:
                translate[k].remove(v)

    return out




if __name__ == "__main__":
    food = load_data()
    
    translate = english_to_rubish(food)

    # Task 1
    possible_allergens = set(itertools.chain.from_iterable(translate.values()))
    print("Number of non allergens:", count_non_allergens(food, possible_allergens))
    

    # Task 2
    assigned = assign(translate)

    sorted_allergens = sorted(assigned.keys())

    s = ",".join([assigned[al] for al in sorted_allergens])
    print("Canonical dangerous list:", s)
