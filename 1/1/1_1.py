from itertools import count
from sys import argv

with open("ex.txt" if (len(argv) > 1 and argv[1] == "e") else "in.txt") as f:
    l = [int(line.strip()) for line in f]

s = list(set(l))
counts = sorted([(el, l.count(el)) for el in s], key=lambda x: x[1])
print(counts[-1][0] * counts[-2][0] * counts[-3][0])