from sys import argv
import heapq

def reachable_coords(coord, dist):
    res = []
    for dx in range(-dist, dist + 1):
        for dy in {dist - abs(dx), -(dist - abs(dx))}:
            res.append((coord[0] + dx, coord[1] + dy))
    return res

def dijkstra(nodes, start, end):
    queue = [(0, start)]
    seen = set()
    while queue:
        dist, node = heapq.heappop(queue)
        if node == end:
            return dist
        if node in seen:
            continue
        seen.add(node)
        for neighbor in nodes[node]:
            if neighbor not in seen:
                heapq.heappush(queue, (dist + 1, neighbor))
    return float("inf")

def compute_coord(coord, dist):
    return set(reachable_coords(coord, dist))

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    nodes = {}
    for line in f:
        parts = line.strip().split("-")
        if parts[0] not in nodes:
            nodes[parts[0]] = []
        other = parts[1].split(",")
        for o in other:
            nodes[parts[0]].append(o)
            if o not in nodes:
                nodes[o] = [parts[0]]
            else:
                nodes[o].append(parts[0])

corners = [node for node in nodes if len(nodes[node]) == 2]
corn = {(40 + dx, 46 + dy) for dx in (-20, 20) for dy in (-20, 20)}

result = (
    compute_coord((47, 30), dijkstra(nodes, "1", "2026"))
    & compute_coord((29, 59), dijkstra(nodes, "2", "2026"))
    & compute_coord((56, 35), dijkstra(nodes, "3", "2026"))
    & compute_coord((40, 46), dijkstra(nodes, "215", "2026"))
)

for c in corners:
    potential_coords = (
        compute_coord((47, 30), dijkstra(nodes, "1", c))
        & compute_coord((29, 59), dijkstra(nodes, "2", c))
        & compute_coord((56, 35), dijkstra(nodes, "3", c))
        & corn
    )

    if len(potential_coords) == 1:
        coord = potential_coords.pop()
        result &= compute_coord(coord, dijkstra(nodes, c, "2026"))

print(result)