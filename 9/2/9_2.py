from sys import argv
from math import isqrt

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    seed = f.readline().split()[-1]
    start, length = (int(f.readline().split()[-1]) for _ in range(2))

start += 10**14
seed_length = len(seed)
password = []

for i in range(start - 1, start + length - 1):
    while i >= seed_length:
        relative = i - seed_length
        n = (1 + isqrt(8 * relative + 1)) // 2
        offset = relative - n * (n - 1) // 2
        i = 2 * n - 2 - offset
    password.append(seed[i])

print("".join(password))