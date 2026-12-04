#with open("mini-input.txt", "r") as file:
with open("input.txt", "r") as file:
    lines = file.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].strip()

def is_square(x1, y, x2, lines):
    distance = x2 - x1

    if y + distance >= len(lines[x1]):
        return False

    corners = (
        lines[x1][y],
        lines[x2][y],
        lines[x1][y + distance],
        lines[x2][y + distance]
    )

    return all([c == '#' for c in corners])

count = 0

for x in range(len(lines)):
    for y in range(len(lines[x])):
        if lines[x][y] != '#':
            continue
        for x2 in range(x + 1,len(lines)):
            if lines[x2][y] != '#':
                continue
            if is_square(x, y, x2, lines):
                count += 1

print("Part 1:", count)

trees = {(r, c) for r, line in enumerate(lines)
                for c, ch in enumerate(line) if ch == '#'}

count = 0
for (r1, c1) in trees:
    for (r2, c2) in trees:
        if (r1, c1) == (r2, c2):
            continue
        dr, dc = r2 - r1, c2 - c1
        if (r2 - dc, c2 + dr) in trees and (r1 - dc, c1 + dr) in trees:
            count += 1

print("Part 2:", count // 4)