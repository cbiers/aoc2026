from sys import argv
from itertools import combinations

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    grid = {(x, y) for y, line in enumerate(f) for x, c in enumerate(line) if c == "#"}

print(sum(1 for (i, j), (k, l) in combinations(sorted(grid), 2) if (dx := k - i) > 0 and (dy := l - j) >= 0 and (i - dy, j + dx) in grid and (k - dy, l + dx) in grid))