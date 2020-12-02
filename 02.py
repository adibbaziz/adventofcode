from collections import Counter


def load_data():
    with open("data/02.txt", "r") as f:
        content = f.read().split("\n")

    data = []
    for c in content:
        data.append(
            {
                "rule": [int(i) for i in c.split(":")[0].split(" ")[0].split("-")],
                "letter": c.split(":")[0].split(" ")[1],
                "password": c.split(":")[1].strip(),
            }
        )
    return data


def is_valid_1(password, letter, rule):
    occ = Counter(password)[letter]
    return rule[0] <= occ <= rule[1]


def is_valid_2(password, letter, rule):
    return (password[rule[0] - 1] == letter) ^ int(password[rule[1] - 1] == letter)


if __name__ == "__main__":
    data = load_data()
    print("number of valid passwords for puzzle 1:", sum(is_valid_1(**r) for r in data))
    print("number of valid passwords for puzzle 2:", sum(is_valid_2(**r) for r in data))
