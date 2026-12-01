example = False
input = "in.txt" if not example else "ex.txt"

with open(input) as f:
    l = [int(line.strip()) for line in f]

s = list(set(l))
counts = [[el, 0] for el in s]

for el in l:
    counts[s.index(el)][1] += 1

counts.sort(key=lambda x: x[1])

print(counts[-1][0] * counts[-2][0] * counts[-3][0])