from sys import argv
from heapq import heappop, heappush
from collections import deque

def broadcast_dijkstra(region, starts, ends):
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
    moves, distances = [], []

    for maze, end in zip(region, ends):
        paths = {pos for pos, tile in maze.items() if tile != "#"}

        # Index each tile's destinations by broadcast direction.
        steps = {}
        for x, y in paths:
            targets = ((x + dx, y + dy) for dx, dy in directions)
            steps[x, y] = tuple(
                target if target in paths else (x, y) for target in targets
            )
        moves.append(steps)

        # One BFS from the shelter gives distances for the whole maze.
        dist = {end: 0}
        queue = deque([end])
        while queue:
            pos = queue.popleft()
            for neighbor in steps[pos]:
                if neighbor not in dist:
                    dist[neighbor] = dist[pos] + 1
                    queue.append(neighbor)
        distances.append(dist)

    def remaining(state):
        return max(dist[pos] for dist, pos in zip(distances, state))

    start, goal = tuple(starts), tuple(ends)
    best = {start: 0}
    heap = [(remaining(start), 0, start)]

    while heap:
        _, cost, state = heappop(heap)
        if cost != best[state]:
            continue
        if state == goal:
            return cost

        next_cost = cost + 1
        for direction in range(len(directions)):
            next_state = tuple(
                steps[pos][direction] for steps, pos in zip(moves, state)
            )
            if next_cost < best.get(next_state, float("inf")):
                best[next_state] = next_cost
                priority = next_cost + remaining(next_state)
                heappush(heap, (priority, next_cost, next_state))

    raise ValueError("No broadcast sequence reaches all shelters")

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
    starts = []
    ends = []
    for la in region:
        start = min(pos for pos, tile in la.items() if tile == "@")
        end = min(pos for pos, tile in la.items() if tile == "S")
        starts.append(start)
        ends.append(end)
    res *= broadcast_dijkstra(region, starts, ends)
print(res)