from sys import argv

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    program = f.readline().strip()

print(6 * len(program) - max(map("rvbgyo".index, program), default=0))