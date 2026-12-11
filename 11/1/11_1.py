from sys import argv

def evaluate(instructions, value):
    for instr in instructions:
        if "cond" in instr and instr["cond"] == "<" and not (value < instr["cond_val"]):
            continue
        if "cond" in instr and instr["cond"] == ">" and not (value > instr["cond_val"]):
            continue
        if instr["op"] == "+":
            value += instr["val"]
        elif instr["op"] == "-":
            value = instr["val"] - value
    return value

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    instructions = []
    for line in f:
        parts = line.strip().split()
        instructions.append({})
        if parts[3] == "+":
            instructions[-1]["op"] = "+"
            instructions[-1]["val"] = int(parts[4])
        elif parts[3] == "-":
            instructions[-1]["op"] = "-"
            instructions[-1]["val"] = int(parts[2])
        if len(parts) > 5:
            if parts[7] == "<":
                instructions[-1]["cond"] = "<"
                instructions[-1]["cond_val"] = int(parts[8])
            elif parts[7] == ">":
                instructions[-1]["cond"] = ">"
                instructions[-1]["cond_val"] = int(parts[8])

print(evaluate(instructions, 2026))