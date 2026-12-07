from sys import argv
from functools import cache

@cache
def evaluate(name):
    match instructions[name]:
        case ["at", coords]:
            return tuple(map(int, coords.split(",")))
        case ["between", a, "and", b]:
            return tuple((x + y) // 2 for x, y in zip(evaluate(a), evaluate(b)))
        case [offset, "from", ref]:
            return tuple(x + y for x, y in zip(evaluate(ref), map(int, offset.split(","))))

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    instructions = {name: rest for name, _, *rest in map(str.split, f)}

print(evaluate("SHOVEL"))