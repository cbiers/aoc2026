from sys import argv
from math import prod
from collections import Counter

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    print(prod(i for i, _ in Counter(map(int, f)).most_common(3)))