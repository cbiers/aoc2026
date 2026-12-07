from sys import argv
from functools import cache
from z3 import Reals, Solver

@cache
def coords(name):
    return Reals(f"{name}_x {name}_y")

solver = Solver()

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    for name, _, *instr in map(str.split, f):
        p = coords(name)
        match instr:
            case ["at", pos]:
                solver.add(*(x == y for x, y in zip(p, map(int, pos.split(",")))))
            case ["between", a, "and", b]:
                solver.add(*(2 * x == y + z for x, y, z in zip(p, coords(a), coords(b))))
            case [offset, "from", ref]:
                solver.add(*(x == y + z for x, y, z in zip(p, coords(ref), map(int, offset.split(",")))))

solver.check()
print(",".join(map(str, map(solver.model().eval, coords("X")))))