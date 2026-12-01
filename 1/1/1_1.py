example = False
input = "in.txt" if not example else "ex.txt"

l = []
with open(input) as f:
    for line in f:
        l.append(int(line.strip()))

s = list(set(l))
counts = {}

for el in l:
    if el not in counts:
        counts[el] = 0
    counts[el] += 1

largest = list(s)[:3]
largest.sort(key=lambda x: counts[x])

for i in range(3, len(s)):
    el = s[i]
    if counts[el] > counts[largest[0]]:
        largest[0] = el
        largest.sort(key=lambda x: counts[x])

print(largest)
print(largest[0] * largest[1] * largest[2])