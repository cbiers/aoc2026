from sys import argv

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    program = f.readline().strip()

seq = "roygbv"
current = "r"
total = 0

for step in program:
    total += (seq.index(step) - seq.index(current)) % len(seq) if step != current else 6
    current = step

print(total)