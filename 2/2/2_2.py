from sys import argv

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    program = list(f.readline().strip())

current = "r"
pref = {"r" : "rvbgyo", "o" : "orvbgy", "y" : "yorvbg", "g" : "gyorvb", "b" : "bgyorv", "v" : "vbgroy"}
total = 0

while len(program) > 0:
    for p in pref[current]:
        if p in program:
            total += 6 - pref[current].index(p)
            program.remove(p)
            current = p
            break

print(total)