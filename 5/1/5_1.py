from sys import argv
from functools import reduce

def press_button(n, b):
    if b == "bksp":
        return n // 10
    if b == "oct":
        return int(format(n, "o"))
    if "->" in b:
        return int(str(n).replace(*b.split("->")))
    if b[0] == "*":
        return n * int(b[1:])
    if b[0] == "/":
        return n // int(b[1:])
    return n * 10 ** len(b) + int(b)

buttons = ["9", "*9", "/2", "1->9", "oct", "bksp"] if argv[1:2] == ["e"] else ["/3", "1->9", "oct", "*5", "2", "0->9", "3", "bksp", "*9"]

print(sum(reduce(lambda r, _: r | {press_button(n, b) for n in r for b in buttons}, range(3), {0})))