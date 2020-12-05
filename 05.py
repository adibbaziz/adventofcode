def load_data():
    with open("data/05.txt", "r") as f:
        data = [l.strip() for l in f.readlines()]

    return data


def get_row(s):
    s = s[:7]
    row = 0
    for i, c in enumerate(s[::-1]):
        if c == "B":
            row += 2 ** i
    return row


def get_col(s):
    s = s[-3:]
    col = 0
    for i, c in enumerate(s[::-1]):
        if c == "R":
            col += 2 ** i
    return col


def get_seat_id(s):
    return get_row(s) * 8 + get_col(s)


if __name__ == "__main__":

    data = load_data()
    seats = [get_seat_id(s) for s in data]
    print("Highest seat id:", max(seats))

    missing = [s for s in range(min(seats), max(seats)) if s not in seats][0]
    print("Missin seat:", missing)
