def load_data():
    with open("data/07.txt", "r") as f:
        data = f.readlines()
    return data


def get_container(s):
    s = s.split("contain")[0]
    s = s.replace("bags", "").strip()
    return s


def get_contained_bags(s):
    s = s.split("contain")[1].strip()
    s = s.replace(".", "").replace("bags", "")
    s = s.replace("bag", "")
    s = s.split(", ")

    d = {" ".join(bag.split(" ")[1:]).strip(): bag.split(" ")[0] for bag in s}
    d = {k: 0 if v == "no" else int(v) for k, v in d.items()}

    return d


def contains_color(color, bags):
    accepted_bags = [k for k, v in bags.items() if color in v.keys()]

    return accepted_bags


def get_total_contained(color, bags):
    if "other" in bags[color].keys():
        return 0
    count = 0
    for col, number in bags[color].items():
        count += number
        sub_bags = get_total_contained(col, bags)
        count += number * sub_bags
    return count


def eventually_contains(color, bags):
    valid_bags = contains_color(color, bags)
    new_bags = []
    for col in valid_bags:
        new_bags.extend(contains_color(col, bags))
        new_bags.extend(eventually_contains(col, bags))
    return valid_bags + new_bags


if __name__ == "__main__":
    data = load_data()
    bags = {get_container(s): get_contained_bags(s) for s in data}

    # Part 1
    contains_shiny_gold = set(eventually_contains("shiny gold", bags))
    print(f"There are {len(contains_shiny_gold)} bags that can contain shiny gold")

    # Part 2
    print(f"Shiny gold contains {get_total_contained('shiny gold', bags)} bags")
