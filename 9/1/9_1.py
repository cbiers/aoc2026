from sys import argv

PORTS = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL", "#": ""}
PRICES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = ((-1, 0, "L", "R"), (1, 0, "R", "L"), (0, -1, "U", "D"), (0, 1, "D", "U"))

def find_value(x, y):
    neighbors = [(direction, opposite, grid.get((x + dx, y + dy), "#")) for dx, dy, direction, opposite in DIRECTIONS]
    matches = [tile for tile in PRICES if all(other == "." or (direction in PORTS[tile]) == (opposite in PORTS[other]) for direction, opposite, other in neighbors)]
    return matches[0] if len(matches) == 1 else "."


with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    grid = {(x, y): tile for y, line in enumerate(f) for x, tile in enumerate(line.strip())}

while repairs := {(x, y): shape for (x, y), tile in grid.items() if tile == "." and (shape := find_value(x, y)) != "."}:
    grid.update(repairs)

print(sum(PRICES.get(tile, 0) * (1 + y + 1000 * x)for (x, y), tile in grid.items()))