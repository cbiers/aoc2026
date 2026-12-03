from sys import argv

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    grid = {(x, y) for y, line in enumerate(f) for x, c in enumerate(line) if c == "#"}

count = 0

for el in grid:
    for el2 in grid:
        if el == el2:
            continue
        i, j = el
        k, l = el2
        gapx = k - i
        gapy = l - j
        if (i - gapy, j + gapx) in grid and (k - gapy, l + gapx) in grid:
            count += 1
         
print(count // 4)