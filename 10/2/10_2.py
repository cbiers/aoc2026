from sys import argv

def dijkstra(la, start, end):
    import heapq
    heap = [(0, start)]
    visited = set()
    while heap:
        cost, pos = heapq.heappop(heap)
        if pos == end:
            return cost
        if pos in visited:
            continue
        visited.add(pos)
        x, y = pos
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_pos = (x + dx, y + dy)
            if la.get(new_pos) == "#":
                continue
            if new_pos in la and new_pos not in visited:
                heapq.heappush(heap, (cost + 1, new_pos))
    return -1

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    regions = []
    labyrinths = []
    labyrinth = {}
    x, y = 0, 0
    for line in f:
        line = line.strip()
        if line and line[0] == "-":
            regions.append(labyrinths)
            labyrinths = []
        elif line:
            for x, tile in enumerate(line):
                labyrinth[(x, y)] = tile
            y += 1
        else:
            if labyrinth:
                labyrinths.append(labyrinth)
                labyrinth = {}
                x, y = 0, 0
    if labyrinth:
        labyrinths.append(labyrinth)
    if labyrinths:
        regions.append(labyrinths)

res = 1

for region in regions:
    sum = 0
    for la in region:
        start = min(pos for pos, tile in la.items() if tile == "@")
        end = min(pos for pos, tile in la.items() if tile == "S")
        sum += dijkstra(la, start, end)
    res *= sum
print(res)