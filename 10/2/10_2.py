from collections import deque
from heapq import heappop, heappush
from math import inf, prod
from re import split
from sys import argv

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))

def maze_data(text):
    tiles = {(x, y): tile for y, row in enumerate(text.splitlines()) for x, tile in enumerate(row) if tile in ".@S"}
    start, = (pos for pos, tile in tiles.items() if tile == "@")
    goal, = (pos for pos, tile in tiles.items() if tile == "S")
    moves = {(x, y): tuple(target if (target := (x + dx, y + dy)) in tiles else (x, y) for dx, dy in DIRECTIONS) for x, y in tiles}
    distance = {goal: 0}
    queue = deque([goal])
    while queue:
        pos = queue.popleft()
        for neighbor in moves[pos]:
            if neighbor not in distance:
                distance[neighbor] = distance[pos] + 1
                queue.append(neighbor)
    return start, goal, moves, distance

def broadcast_cost(region):
    start, goal, moves, distances = zip(*map(maze_data, split(r"\n{2,}", region)))
    def remaining(state):
        return max(dist[pos] for dist, pos in zip(distances, state))
    best = {start: 0}
    heap = [(remaining(start), 0, start)]
    while heap:
        _, cost, state = heappop(heap)
        if cost != best[state]:
            continue
        if state == goal:
            return cost
        next_cost = cost + 1
        destinations = (steps[pos] for steps, pos in zip(moves, state))
        for next_state in zip(*destinations):
            if next_cost < best.get(next_state, inf):
                best[next_state] = next_cost
                priority = next_cost + remaining(next_state)
                heappush(heap, (priority, next_cost, next_state))
    raise ValueError("No broadcast sequence reaches all shelters")

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    text = "\n".join(line.strip() for line in f)

regions = (block.strip() for block in split(r"(?m)^-.*$", text) if block.strip())
print(prod(map(broadcast_cost, regions)))