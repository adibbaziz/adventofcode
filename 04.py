def load_data():
    with open("data/04.txt", "r") as f:
        data = f.read()

    data = data.split("\n\n")
    data = [d.replace("\n", " ") for d in data]

    data = [d.split(" ") for d in data]

    data = [{c.split(":")[0]: c.split(":")[1] for c in d if len(c)} for d in data]

    return data


def is_valid_1(r):
    if len(r) == 8:
        return True
    elif len(r) == 7 and "cid" not in r:
        return True
    else:
        return False


def is_valid_2(r):
    if len(r) == 8:
        return is_valid_aux(r)
    elif len(r) == 7 and "cid" not in r:
        return is_valid_aux(r)
    else:
        return False


def is_valid_aux(r):
    byr = 1920 <= int(r["byr"]) <= 2002
    iyr = 2010 <= int(r["iyr"]) <= 2020
    eyr = 2020 <= int(r["eyr"]) <= 2030

    if "in" in r["hgt"]:
        hgt = 59 <= int(r["hgt"].replace("in", "")) <= 76
    else:
        hgt = 150 <= int(r["hgt"].replace("cm", "")) <= 193

    try:
        _ = int(r["hcl"][1:], 16)
        assert r["hcl"][0] == "#"
        hcl = True
    except:
        hcl = False

    ecl = r["ecl"] in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]

    pid = len(r["pid"]) == 9

    return byr and iyr and eyr and hgt and hcl and ecl and pid


if __name__ == "__main__":
    data = load_data()

    print("task 1 valid passports: ", sum(is_valid_1(r) for r in data))
    print("task 2 valid passports: ", sum(is_valid_2(r) for r in data))
