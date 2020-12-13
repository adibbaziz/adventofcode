from collections import Counter
from pprint import pprint

def load_data():
    with open("data/10.txt", "r") as f:
        data = [int(l) for l in f.readlines()]
    return data




def count(i):
    """count paths between i and i + 3"""
    pass


if __name__ == "__main__":
    adapters = load_data()

    sorted_adapters = sorted(adapters)
    diff = [sorted_adapters[i+1] - sorted_adapters[i] for i in range(len(adapters)-1)]
    hist = Counter(diff)

    print(sorted_adapters)

    # Task 1
    print("Answer:", (hist[1] + 1)*(hist[3] +1))

    # Task 2
    for i in range(len(adapters)-3):
        print([
            e for e in sorted_adapters[i:i+3] if e in (
                sorted_adapters[i] + k for k in range(4)
            )
            ])
    

    