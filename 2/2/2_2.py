from sys import argv
from collections import Counter

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    program = Counter(f.readline().strip())

seq = "vbgyor"
current = "r"
pref = {c: seq[i:] + seq[:i] for i, c in enumerate(seq)}
total = 0

while program:
    i, p = next((i, p) for i, p in enumerate(pref[current]) if program[p])
    total += 6 * program[p] - i
    del program[p]
    current = p

print(total)