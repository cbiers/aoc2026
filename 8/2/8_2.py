from sys import argv
from math import isqrt

def previous_index(i, seed_length):
    relative = i - seed_length
    n = (1 + isqrt(8 * relative + 1)) // 2
    offset = relative - n * (n - 1) // 2
    return 2 * n - 2 - offset

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    lines = f.readlines()
    seed = lines[0].strip().split()[1]
    start = int(lines[1].strip().split()[2]) + 100000000000000
    length = int(lines[2].strip().split()[2])

end = start - 1 + length

for index in range(start - 1, end):
    i = index
    while i >= len(seed):
        i = previous_index(i, len(seed))
    print(seed[i], end="")
print()