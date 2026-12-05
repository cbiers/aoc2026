from sys import argv, setrecursionlimit

setrecursionlimit(10000)

def press_button(current, button):
    if button == "bksp":
        res = current[:-1]
        if res == "":
            return "0"
        return res
    elif button == "oct":
        return oct(int(current))[2:]
    elif button.startswith("1->"):
        return current.replace("1", button[-1])
    elif button.startswith("0->"):
        return current.replace("0", button[-1])
    elif button.startswith("*"):
        return str(int(current) * int(button[1:]))
    elif button.startswith("/"):
        return str(int(current) // int(button[1:]))
    else:
        if current == "0":
            current = ""
        return current + button

def press_buttons(current):
    init_len = len(reachable)
    new = []
    for button in buttons:
        res = press_button(current, button)
        if res not in reachable and len(res) <= 4:
            reachable.add(res)
            new.append(res)
    if len(reachable) > init_len:
        for el in new:
            press_buttons(el)

buttons = ["9", "*9", "/2", "1->9", "oct", "bksp"] if argv[1:2] == ["e"] else ["/3", "1->9", "oct", "*5", "2", "0->9", "3", "bksp", "*9"]

reachable = set(["0"])
press_buttons("0")

print(sum(int(x) for x in reachable))