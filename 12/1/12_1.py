from sys import argv
from heapq import heappop, heappush
from math import inf

SIDES = {
    "N": (0, -1, "S"),
    "E": (1, 0, "W"),
    "S": (0, 1, "N"),
    "W": (-1, 0, "E")
}


def entrances(n):
    m = n // 2
    return {"N": (m, 0), "E": (n - 1, m), "S": (m, n - 1), "W": (0, m)}


def door_distances(graph, doors):
    result = {}

    for a, start in doors.items():
        best, heap = {start: 0}, [(0, start)]

        while heap:
            cost, node = heappop(heap)
            if cost != best[node]:
                continue

            for neighbor, weight in graph[node]:
                new = cost + weight
                if new < best.get(neighbor, inf):
                    best[neighbor] = new
                    heappush(heap, (new, neighbor))

        result.update({
            (a, b): best.get(end, inf)
            for b, end in doors.items()
        })

    return result


def mundane_distances(grid):
    paths = {
        (x, y)
        for y, row in enumerate(grid)
        for x, tile in enumerate(row)
        if tile == "."
    }

    graph = {
        (x, y): [
            (p, 1) for dx, dy, _ in SIDES.values()
            if (p := (x + dx, y + dy)) in paths
        ]
        for x, y in paths
    }

    return door_distances(graph, entrances(len(grid)))


def recursive_distances(grid, distances):
    n = len(grid)
    graph = {}

    for y, row in enumerate(grid):
        for x, name in enumerate(row):
            for a, (dx, dy, opposite) in SIDES.items():
                edges = [
                    ((x, y, b), weight)
                    for b in SIDES
                    if a != b and (weight := distances[name][a, b]) < inf
                ]

                nx, ny = x + dx, y + dy
                if 0 <= nx < n and 0 <= ny < n:
                    edges.append(((nx, ny, opposite), 1))

                graph[x, y, a] = edges

    doors = {a: (x, y, a) for a, (x, y) in entrances(n).items()}
    return door_distances(graph, doors)


rooms = {}

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    for line in map(str.strip, f):
        if not line:
            continue

        if line.startswith("Room"):
            name = line.split('"')[1]
            rooms[name] = {"recursive": [], "mundane": []}
        else:
            mode = "mundane" if set(line) <= {".", "#"} else "recursive"
            rooms[name][mode].append(line)

distances = {
    name: mundane_distances(room["mundane"])
    for name, room in rooms.items()
}

for _ in range(9):
    distances = {
        name: recursive_distances(room["recursive"], distances)
        for name, room in rooms.items()
    }

print(distances["T"]["W", "E"])