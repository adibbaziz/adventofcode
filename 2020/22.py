from pprint import pprint 


def load_data():
    with open("data/22.txt", "r") as f:
        p1, p2 = f.read().split("\n\n")
    p1 = [int(l.strip()) for l in p1.split("\n")[1:]]
    p2 = [int(l.strip()) for l in p2.split("\n")[1:] if len(l)]

    return p1, p2

if __name__ == "__main__":
    p1, p2 = load_data()

    pprint(p1)

