from operator import le
from sys import argv

def possible(l):
    check = [[] for i in range(len(l[0]))]
    for i in range(len(l)):
        for j in range(len(l[i])):
            check[j].append(l[i][j])
    for c in check:
        if len(set(c)) != 1:
            if len(set(c)) == 2 and "?" in set(c):
                continue
            return False
    return True


with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    codes = "".join(line.strip() for line in f)

    shortest = len(codes)
    for i in range(len(codes), 0, -1):
        l = [codes[j:j+i] for j in range(0, len(codes), i)]
        if possible(l):
            shortest = i

print(shortest)