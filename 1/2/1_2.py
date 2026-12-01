from sys import argv
from math import prod
from collections import Counter
from heapq import nsmallest

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    print(prod(nsmallest(3, c := Counter(map(int, f)), key=c.get)))  