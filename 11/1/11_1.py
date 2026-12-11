from sys import argv

acc = 2026

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    for parts in map(str.split, f):
        if len(parts) == 5 or (acc < int(parts[8]) if parts[7] == "<" else acc > int(parts[8])):
            acc = acc + int(parts[4]) if parts[3] == "+" else int(parts[2]) - acc
            
print(acc)