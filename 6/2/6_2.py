from sys import argv
from collections import defaultdict

def bfs(start):
    d, queue = {start: 0}, [start]
    for a in queue:
        for b in nodes[a] - d.keys():
            d[b] = d[a] + 1
            queue.append(b)
    return d

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    nodes = defaultdict(set)
    for a, others in (line.strip().split("-") for line in f):
        for b in others.split(","):
            nodes[a].add(b)
            nodes[b].add(a)

x, y = 47, 30
dx, dy = 29 - x, 59 - y
d1, d2, dt = map(bfs, ("1", "2", "2026"))

u, v = (
    x + s * y + dt[c] - d1[c]
    for s in (1, -1)
    for c in nodes
    if len(nodes[c]) == 2 and d2[c] - d1[c] == dx + s * dy
)

print(f"{(u + v) // 2},{(u - v) // 2}")