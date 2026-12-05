from sys import argv

buttons = ["9", "*9", "/2", "1->9", "oct", "bksp"] if argv[1:2] == ["e"] else ["/3", "1->9", "oct", "*5", "2", "0->9", "3", "bksp", "*9"]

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

print(sum(sum(batch) for reachable in [{0}] if (pending := {0}) for batch in iter(lambda: pending, set()) if not reachable.update(batch) and (pending := {r for n in batch for b in buttons if (r := press_button(n, b)) <= 9999} - reachable) is not None))