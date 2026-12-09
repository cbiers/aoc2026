from sys import argv

PORTS = {
    "|": {"U", "D"}, "-": {"L", "R"},
    "F": {"D", "R"}, "7": {"D", "L"},
    "L": {"U", "R"}, "J": {"U", "L"},
}
DIRECTIONS = (
    (-1, 0, "L", "R"), (1, 0, "R", "L"),
    (0, -1, "U", "D"), (0, 1, "D", "U"),
)
PRICES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def update_connections(pos, grid, connections):
    x, y = pos
    for dx, dy, _, opposite in DIRECTIONS:
        neighbor = x + dx, y + dy
        if neighbor in connections:
            connections[neighbor][opposite] = grid[pos]


def find_value(neighbors):
    required, allowed = set(), set()

    for _, _, direction, opposite in DIRECTIONS:
        tile = neighbors.get(direction, "#")
        if tile == ".":
            allowed.add(direction)
        elif tile in PORTS and opposite in PORTS[tile]:
            required.add(direction)
            allowed.add(direction)

    matches = [
        tile for tile, ports in PORTS.items()
        if required <= ports <= allowed
    ]
    return matches[0] if len(matches) == 1 else "."


with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    grid = {
        (x, y): tile
        for y, line in enumerate(f)
        for x, tile in enumerate(line.strip())
    }

connections = {pos: {} for pos in grid}
for pos in grid:
    update_connections(pos, grid, connections)

changed = True
while changed:
    changed = False
    for pos, tile in grid.items():
        if tile == "." and (shape := find_value(connections[pos])) != ".":
            grid[pos] = shape
            update_connections(pos, grid, connections)
            changed = True

print(sum(
    PRICES.get(tile, 0) * (1 + y + 1000 * x)
    for (x, y), tile in grid.items()
))