from sys import argv

PORTS = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL", "#": ""}
PRICES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
STEPS = {"L": (-1, 0, "R"), "R": (1, 0, "L"), "U": (0, -1, "D"), "D": (0, 1, "U"),}


def neighbors(pos):
    x, y = pos
    for direction, (dx, dy, opposite) in STEPS.items():
        yield direction, (x + dx, y + dy), opposite


def choices(board, pos):
    nearby = [(direction, opposite, board.get(neighbor, "#")) for direction, neighbor, opposite in neighbors(pos)]
    return [tile for tile in PRICES if all(other == "." or (direction in PORTS[tile]) == (opposite in PORTS[other]) for direction, opposite, other in nearby)]

def valid_circuits(board):
    unseen = {pos for pos, tile in board.items() if tile != "."}
    while unseen:
        stack = [unseen.pop()]
        size, open_end = 0, False
        while stack:
            pos = stack.pop()
            size += 1
            for direction, neighbor, opposite in neighbors(pos):
                if direction not in PORTS[board[pos]]:
                    continue
                other = board.get(neighbor, "#")
                if other == ".":
                    open_end = True
                elif opposite not in PORTS[other]:
                    return False
                elif neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        if not open_end and size < len(board):
            return False
    return True

def search(board):
    while True:
        options = {pos: choices(board, pos) for pos, tile in board.items() if tile == "."}
        if not all(options.values()):
            return None
        forced = {pos: tiles[0] for pos, tiles in options.items() if len(tiles) == 1}
        if not forced:
            break
        board.update(forced)
    if not valid_circuits(board):
        return None
    if not options:
        return board
    pos = min(options, key=lambda p: len(options[p]))
    for tile in options[pos]:
        if (result := search(board | {pos: tile})) is not None:
            return result
    return None

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    board = {(x, y): tile for y, line in enumerate(f) for x, tile in enumerate(line.strip()) if tile != "#"}

repaired = search(board)

print(sum(PRICES[tile] * (1 + y + 1000 * x)for (x, y), tile in repaired.items()))