from math import gcd
from functools import reduce


def load_data():
    with open("data/13.txt", "r") as f:
        n, l = [l.strip() for l in f.readlines()]

    return int(n), l.split(",")


def time_to_arrival(bus_id, timestamp):
    minutes = timestamp
    while True:
        if minutes % bus_id == 0:
            return minutes - timestamp
        else:
            minutes += 1


def bezout_fct(a, b):
    if b == 0:
        return 1, 0
    else:
        u, v = bezout_fct(b, a % b)
        return v, u - (a // b)*v


if __name__ == "__main__":
    n, l = load_data()

    # Task 1
    times = [(int(t), time_to_arrival(int(t), n)) for t in l if t != "x"]
    first_bus = sorted(times, key=lambda x: x[1])[0]

    print("Answer task 1:", first_bus[0] * first_bus[1])

    # Task 2
    buses = [int(b) for b in l if b != "x"]
    offsets = [i for i, b in enumerate(l) if b != "x"]

    print(buses, offsets)

    """
    Theoreme des restes chinois:
    Soit n l'entier a trouver, on a pour tout i :
    t = offset[i] modulo buses[i]

    La solution est :
    t = sum(  e[i] * buses[i] for i ...)
    avec 
    e[i] = y[i] * product(buses[j] if j != i)
    y[i] tq e[i] = 1 
    """

    prod = reduce(lambda x, y: x * y, buses)
    b_hat = [prod // b for b in buses]
    y = [bezout_fct(buses[i], b_hat[i])[1] for i in range(len(buses))]
    e = [(y[i] * b_hat[i]) % prod for i in range(len(buses))]

    t = sum((-offsets[i] * e[i]) for i in range(len(buses)))
    sol = t % prod

    print("Solution:", sol)


    # print("--------- Checks ---------")
    # for i in range(len(buses)):
    #     print((sol + offsets[i]) % buses[i], "--", e[i] % buses[i])
