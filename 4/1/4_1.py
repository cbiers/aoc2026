from sys import argv
from itertools import zip_longest

with open("ex.txt" if argv[1:2] == ["e"] else "in.txt") as f:
    codes = [line.strip() for line in f]

print(sum(next(i for i in range(1, len(code) + 1) if all(len(set(x) - {"?"}) <= 1 for x in zip_longest(*(code[j:j+i] for j in range(0, len(code), i)), fillvalue="?"))) for code in codes))