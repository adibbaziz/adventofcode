seed            = "spwrnjck"
password_start  = 1680
password_length = 16
offset = 100000000000000

START = password_start - 1
END = START + password_length

def puzzle1():
    s = seed
    step = 1

    while len(s) < password_start + password_length:
        start = step - 1
        end = start + step

        s += s[start:end][::-1]
        step += 1

    return s[START:END]

def puzzle2():

    def find_step(i: int):
        # len of string after s steps :
        # len(seed) + s * (s + 1) / 2

        if i < len(seed):
            return 0

        lo, hi = 1, i - len(seed) + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if len(seed) + mid * (mid + 1) // 2 > i:
                hi = mid
            else:
                lo = mid + 1
        return lo

    def find_prev_idx(i: int, step: int):
        l = len(seed) + step * (step + 1) // 2
        return step + (l - i) - 2

    def find_source_idx(i: int):
        while i >= len(seed):
            s = find_step(i)
            i = find_prev_idx(i, s)
        return i

    res = ""
    for i in range(START + offset, END + offset):
        idx = find_source_idx(i)
        res += seed[idx]

    return res

if __name__ == "__main__":
    print(puzzle1())
    print(puzzle2())
