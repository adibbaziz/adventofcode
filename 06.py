def load_data():
    with open("data/06.txt", "r") as f:
        data = f.read()

    data = [d.split("\n") for d in data.split("\n\n")]
    return data


if __name__ == "__main__":
    data = load_data()

    print("Sum of yes answers: ", sum(len(set("".join(d))) for d in data))
    print(
        "Sum of common yes",
        sum(len(set.intersection(*[set(s) for s in d if len(s) > 0])) for d in data),
    )
