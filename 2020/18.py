from pprint import pprint

def load_data():
    with open("data/18.txt", 'r') as f:
        data = [l.strip() for l in f.readlines()]

    return data


def compute_line(line):
    s = 0
    for c in line:
        if c == ")":
            break
        elif c == " ":
            continue
        elif c == "+":
            s +=



if __name__ == "__main__":
    data = load_data()

    pprint(data[:4])
