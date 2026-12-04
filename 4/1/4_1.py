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
    codes = [line.strip() for line in f]

sum = 0

for code in codes:
    shortest = 10
    for i in range(10, 0, -1):
        l = [code[j:j+i] for j in range(0, len(code), i)]
        if possible(l):
            shortest = i

    sum += shortest

print(sum)