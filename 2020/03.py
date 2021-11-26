def load_data():
    with open("data/03.txt", "r") as f:
        data = [l.strip() for l in f.readlines()]

    return data


def count_trees(data, right, down):
    width = len(data[0])
    count = 0
    j = 0
    for line in data[::down]:
        if line[j] == "#":
            count += 1
        j = (j + right) % width
    return count


if __name__ == "__main__":
    data = load_data()
    print("Part one:")
    print("number of trees for slope 3,1 :", count_trees(data, 3, 1))

    print("Part two:")
    slopes = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]
    prod = 1
    for slope in slopes:
        n_trees = count_trees(data, *slope)
        prod *= n_trees
        print("number of trees for slope 3,1 :", n_trees)
        print("product:", prod)
