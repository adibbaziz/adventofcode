

def load_data():
    with open("data/12.txt", "r") as f:
        data = [l.strip() for l in f.readlines()]

    data = [(l[0], int(l[1:])) for l in data]
    return data


go_left = {"N": "W", "W": "S", "S": "E", "E": "N"}
go_right = {v: k for k, v in go_left.items()}


def turn_ship(orient, inst):
    if inst[0] == "L":
        if inst[1] == 90:
            return go_left[orient]
        elif inst[1] == 180:
            return go_left[go_left[orient]]
        elif inst[1] == 270:
            return go_right[orient]
    else:
        if inst[1] == 90:
            return go_right[orient]
        elif inst[1] == 180:
            return go_right[go_right[orient]]
        elif inst[1] == 270:
            return go_left[orient]


def move(position, orient, inst):
    if inst[0] == "N":
        position[1] += inst[1]
    elif inst[0] == "S":
        position[1] -= inst[1]
    elif inst[0] == "E":
        position[0] += inst[1]
    elif inst[0] == "W":
        position[0] -= inst[1]
    
    elif inst[0] == "F":
        position, _ = move(position, orient, (orient, inst[1]))
    else:
        orient = turn_ship(orient, inst)


    return position, orient


def move_waypoint(pos, wpos, orient, inst):
    if inst[0] == "N":
        wpos[1] += inst[1]
    elif inst[0] == "S":
        wpos[1] -= inst[1]
    elif inst[0] == "E":
        wpos[0] += inst[1]
    elif inst[0] == "W":
        wpos[0] -= inst[1]
    
    elif inst[0] == "F":
        k = inst[1]
        pos[0] += (wpos[0] - pos[0]) * k
        pos[1] += (wpos[1] - pos[1]) * k
    else:
        orient = turn_ship(orient, inst)


    return pos, wpos, orient



"""
position is a list [x, y]
x changes with W and E instructions
y changes with N and S instructions
"""

if __name__ == "__main__":
    data = load_data()
    # print(data[:5])

    # Task 1
    position = [0, 0]
    orient = "E"
    for inst in data:
        position, orient = move(position, orient, inst)
    print("Distance of final position:", sum(abs(p) for p in position))

    # Task 2
    pos = [0, 0]
    wpos = [10, 1] # Waypoint position
    orient = "E"

    for inst in data:
        # print(pos , wpos, inst, orient)
        pos, wpos, orient = move_waypoint(pos, wpos, orient, inst)
    print("Distance of final position:", sum(abs(p) for p in pos))
