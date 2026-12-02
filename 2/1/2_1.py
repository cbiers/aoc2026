from itertools import pairwise, chain
from sys import argv

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    program = f.readline().strip()

seq = "roygbv"

print(sum((seq.index(b) - seq.index(a) - 1) % 6 + 1 for a, b in pairwise(chain("r", program))))