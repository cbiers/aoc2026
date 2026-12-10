from math import prod
from sys import argv

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))

def maze_cost(rows):
    tiles = {(x, y): tile for y, row in enumerate(rows) for x, tile in enumerate(row) if tile in ".@S"}
    start, = (pos for pos, tile in tiles.items() if tile == "@")
    end, = (pos for pos, tile in tiles.items() if tile == "S")
    frontier = {start}
    unvisited = set(tiles) - frontier
    distance = 0
    while frontier:
        if end in frontier:
            return distance
        frontier = {(x + dx, y + dy) for x, y in frontier for dx, dy in DIRECTIONS} & unvisited
        unvisited -= frontier
        distance += 1
    raise ValueError("Shelter is unreachable")

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    regions = f.read().strip().split("\n\n-\n\n")

print(prod(sum(maze_cost(maze.splitlines()) for maze in region.split("\n\n"))for region in regions))