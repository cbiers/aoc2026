from sys import argv

def evaluate(instr):
    if instr not in instructions:
        return "<undefined>"
    if instr["type"] == "lit":
        return instr["x"], instr["y"]
    elif instr["type"] == "mid":
        x1, y1 = evaluate(instructions[instr["start"]])
        x2, y2 = evaluate(instructions[instr["end"]])
        return (x1 + x2) // 2, (y1 + y2) // 2
    elif instr["type"] == "offset":
        ref_x, ref_y = evaluate(instructions[instr["ref"]])
        return ref_x + instr["dx"], ref_y + instr["dy"]

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    instructions = {}
    for line in f:
        parts = line.strip().split()
        instructions[parts[0]] = {}
        if parts[2] == "at":
            instructions[parts[0]]["type"] = "lit"
            x, y = map(int, parts[3].split(","))
            instructions[parts[0]]["x"] = x
            instructions[parts[0]]["y"] = y
        elif parts[2] == "between":
            instructions[parts[0]]["type"] = "mid"
            instructions[parts[0]]["start"] = parts[3]
            instructions[parts[0]]["end"] = parts[5]
        else:
            instructions[parts[0]]["type"] = "offset"
            dx, dy = map(int, parts[2].split(","))
            instructions[parts[0]]["dx"] = dx
            instructions[parts[0]]["dy"] = dy
            instructions[parts[0]]["ref"] = parts[4]

for key in instructions:
    print(key, evaluate(instructions[key]))