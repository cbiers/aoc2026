from sys import argv
from collections import defaultdict

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    nodes = defaultdict(set)
    for a, others in (line.strip().split("-") for line in f):
        for b in others.split(","):
            nodes[a].add(b)
            nodes[b].add(a)

frontier = seen = {n for n in nodes if len(nodes[n]) == 2}

while pending := {b for a in frontier for b in nodes[a]} - seen:
    frontier = pending
    seen |= pending

print(next(iter(frontier)))