from sys import argv

PORTS = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
PRICES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = {
    "L": (-1, 0, "R"), "R": (1, 0, "L"),
    "U": (0, -1, "D"), "D": (0, 1, "U"),
}

def solve(board):
    neighbors = {
        (x, y): {
            direction: ((x + dx, y + dy), opposite)
            for direction, (dx, dy, opposite) in DIRECTIONS.items()
        }
        for x, y in board
    }

    def choices(pos, state):
        required, allowed = set(), set()
        for direction, (neighbor, opposite) in neighbors[pos].items():
            tile = state.get(neighbor)
            if tile == ".":
                allowed.add(direction)
            elif tile is not None and opposite in PORTS[tile]:
                required.add(direction)
                allowed.add(direction)

        return [
            tile for tile, ports in PORTS.items()
            if required <= set(ports) <= allowed
        ]

    def invalid_circuit(state):
        unseen = {pos for pos, tile in state.items() if tile != "."}

        while unseen:
            stack = [unseen.pop()]
            size = 0
            open_end = False

            while stack:
                pos = stack.pop()
                size += 1
                for direction in PORTS[state[pos]]:
                    neighbor, opposite = neighbors[pos][direction]
                    tile = state.get(neighbor)

                    if tile == ".":
                        open_end = True
                    elif tile is None or opposite not in PORTS[tile]:
                        return True
                    elif neighbor in unseen:
                        unseen.remove(neighbor)
                        stack.append(neighbor)

            if not open_end and size < len(state):
                return True

        return False

    def search(state):
        while True:
            forced = {}
            best = None

            for pos, tile in state.items():
                if tile != ".":
                    continue

                options = choices(pos, state)
                if not options:
                    return None
                if len(options) == 1:
                    forced[pos] = options[0]
                elif best is None or len(options) < len(best[1]):
                    best = pos, options

            if not forced:
                break
            state.update(forced)

        if invalid_circuit(state):
            return None
        if best is None:
            return state

        pos, options = best
        for tile in options:
            branch = state.copy()
            branch[pos] = tile
            if (result := search(branch)) is not None:
                return result

        return None

    return search(board.copy())

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    board = {
        (x, y): tile
        for y, line in enumerate(f)
        for x, tile in enumerate(line.strip())
        if tile != "#"
    }

repaired = solve(board)
if repaired is None:
    raise ValueError("No single-loop repair found")

print(sum(
    PRICES[tile] * (1 + y + 1000 * x)
    for (x, y), tile in repaired.items()
))