from sys import argv

def find_value(pos, grid, connections):
    x, y = pos
    if grid[(x, y)] != ".":
        return grid[(x, y)]
    hints = {}
    if "left" in connections[(x, y)]:
        if connections[(x, y)]["left"] == ".":
            hints["left"] = "dot"
        elif connections[(x, y)]["left"] in "-LF":
            hints["left"] = "conn"
        else:
            hints["left"] = "nogo"
    else:
        hints["left"] = "nogo"
    if "right" in connections[(x, y)]:
        if connections[(x, y)]["right"] == ".":
            hints["right"] = "dot"
        elif connections[(x, y)]["right"] in "-7J":
            hints["right"] = "conn"
        else:
            hints["right"] = "nogo"
    else:
        hints["right"] = "nogo"
    if "up" in connections[(x, y)]:
        if connections[(x, y)]["up"] == ".":
            hints["up"] = "dot"
        elif connections[(x, y)]["up"] in "|7F":
            hints["up"] = "conn"
        else:
            hints["up"] = "nogo"
    else:
        hints["up"] = "nogo"
    if "down" in connections[(x, y)]:
        if connections[(x, y)]["down"] == ".":
            hints["down"] = "dot"
        elif connections[(x, y)]["down"] in "|LJ":
            hints["down"] = "conn"
        else:
            hints["down"] = "nogo"
    else:
        hints["down"] = "nogo"
    if hints["left"] == "conn" and hints["right"] == "conn" \
        or (hints["left"] == "dot" and hints["right"] == "conn" or hints["left"] == "conn" and hints["right"] == "dot") and hints["up"] == "nogo" and hints["down"] == "nogo" \
        or (hints["left"] == "dot" and hints["right"] == "dot" and hints["up"] == "nogo" and hints["down"] == "nogo"):
        return "-"
    if ((hints["up"] == "conn" and hints["down"] == "conn") \
        or ((hints["up"] == "dot" and hints["down"] == "conn" or hints["up"] == "conn" and hints["down"] == "dot") and hints["left"] == "nogo" and hints["right"] == "nogo") \
        or (hints["up"] == "dot" and hints["down"] == "dot" and hints["left"] == "nogo" and hints["right"] == "nogo")):
        return "|"
    if hints["left"] == "conn" and hints["down"] == "conn" \
        or (hints["left"] == "dot" and hints["down"] == "conn" or hints["left"] == "conn" and hints["down"] == "dot") and hints["up"] == "nogo" and hints["right"] == "nogo" \
        or (hints["left"] == "dot" and hints["down"] == "dot" and hints["up"] == "nogo" and hints["right"] == "nogo"):
        return "7"
    if hints["right"] == "conn" and hints["down"] == "conn" \
        or (hints["right"] == "dot" and hints["down"] == "conn" or hints["right"] == "conn" and hints["down"] == "dot") and hints["up"] == "nogo" and hints["left"] == "nogo" \
        or (hints["right"] == "dot" and hints["down"] == "dot" and hints["up"] == "nogo" and hints["left"] == "nogo"):
        return "F"
    if hints["left"] == "conn" and hints["up"] == "conn" \
        or (hints["left"] == "dot" and hints["up"] == "conn" or hints["left"] == "conn" and hints["up"] == "dot") and hints["down"] == "nogo" and hints["right"] == "nogo" \
        or (hints["left"] == "dot" and hints["up"] == "dot" and hints["down"] == "nogo" and hints["right"] == "nogo"):
        return "J"
    if hints["right"] == "conn" and hints["up"] == "conn" \
        or (hints["right"] == "dot" and hints["up"] == "conn" or hints["right"] == "conn" and hints["up"] == "dot") and hints["down"] == "nogo" and hints["left"] == "nogo" \
        or (hints["right"] == "dot" and hints["up"] == "dot" and hints["down"] == "nogo" and hints["left"] == "nogo"):
        return "L"
    return "."

def update_connections(pos, grid, connections):
    x, y = pos
    tile = grid[pos]

    for neighbor, direction in (
        ((x - 1, y), "right"),
        ((x + 1, y), "left"),
        ((x, y - 1), "down"),
        ((x, y + 1), "up"),
    ):
        if neighbor in connections:
            connections[neighbor][direction] = tile

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    grid = {(x, y): e for y, line in enumerate(f) for x, e in enumerate(line.strip())}

connections = { (x, y): {} for (x, y) in grid }

prices = {"|": 2, "-": 3, "7": 7, "F": 5, "J": 13, "L": 11}

for (x, y) in grid:
    if x > 0 and (x-1, y) in grid:
        connections[(x, y)]["left"] = grid[(x-1, y)]
    if x < max(x for x, y in grid) and (x+1, y) in grid:
        connections[(x, y)]["right"] = grid[(x+1, y)]
    if y > 0 and (x, y-1) in grid:
        connections[(x, y)]["up"] = grid[(x, y-1)]
    if y < max(y for x, y in grid) and (x, y+1) in grid:
        connections[(x, y)]["down"] = grid[(x, y+1)]

decrease = True

while(decrease):
    decrease = False
    for (x, y) in grid:
        if grid[(x, y)] == ".":
            grid[(x, y)] = find_value((x, y), grid, connections)
            update_connections((x, y), grid, connections)
            if grid[(x, y)] != ".":
                decrease = True

res = 0

for (x, y) in grid:
    if grid[(x, y)] in prices:
        res += prices[grid[(x, y)]] * (1 + y + 1000 * x)
print(res)