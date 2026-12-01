from sys import argv
from math import prod

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    l = [int(line) for line in f]

print(prod(sorted(set(l), key=l.count)[-3:]))