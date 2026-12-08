from sys import argv

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    lines = f.readlines()
    seed = lines[0].strip().split()[1]
    start = int(lines[1].strip().split()[2]) + 100000000000000
    length = int(lines[2].strip().split()[2])

n = 1
current = list(seed)
while len(current) < start + length:
    current += list(reversed(current[n - 1:n + - 1 + n]))
    n += 1

print("".join(current[start - 1:start - 1 + length]))