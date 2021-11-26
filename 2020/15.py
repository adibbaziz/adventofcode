

def get_next_number(l):
    if l[-1] not in l[:-1]:
        return 0
    out = []
    for i, e in enumerate(l[:-1]):
        if e == l[-1]:
            out.append(len(l) - i - 1)
    return min(out)
    

def get_next_number_v2(l, last_pos):
    if l[-1] in last_pos.keys():
        diff = len(l) - last_pos[l[-1]]
        last_pos[l[-1]] = len(l)
        return diff, last_pos
    
    last_pos[l[-1]] = len(l)
    return 0, last_pos

def run_game(inp, rounds):
    state = {
        "last_idx": dict(zip(inp[:-1], range(len(inp) - 1))),
        "last_num": inp[-1],
        "len": len(inp),
    }

    counter = len(inp)
    while counter < rounds:
        last_num = state["last_num"]
        if last_num in state["last_idx"]:
            prev_idx = state["last_idx"][last_num]
            new_num = state["len"] - prev_idx - 1
        else:
            new_num = 0
        state["last_idx"][last_num] = state["len"] - 1
        state["len"] += 1
        state["last_num"] = new_num
        counter += 1

    return state

if __name__ == "__main__":
    data = [0, 8, 15, 2, 12, 1, 4]

    # Task 1
    l = [e for e in data]
    while len(l) < 2020:
        l.append(get_next_number(l))
    print(f"{len(l)}th spoken number task 1:", l[-1])

    # l = [e for e in data]
    # last_pos = {}
    # while len(l) < 2020:
    #     n, last_pos = get_next_number_v2(l, last_pos)
    #     l.append(n)
    # print(last_pos)
    # print(f"{len(l)}th spoken number task 1:", l[-1])

    # Task 2
    l = [e for e in data]
    state = run_game(l, 30000000)
    print(f"{len(l)}th spoken number task 2:", state["last_num"])  
    
