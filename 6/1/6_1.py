from sys import argv
import heapq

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

for node in nodes:
    if node not in corners:
        dists = [dijkstra(nodes, node, corner) for corner in corners]
        if all(d == dists[0] for d in dists):
            print(f"Node {node} has equal distances to all corners: {dists}")