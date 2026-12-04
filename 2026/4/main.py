#with open("mini-input.txt", "r") as file:
with open("input.txt", "r") as file:
    lines = file.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].strip()

colors = "roybgv"

from itertools import permutations, product
import re

def works(line, pattern):
    printed = ""
    while len(printed) < len(line):
        printed += pattern

    printed = printed[:len(line)]
    x = line.replace('?', '.')

    return bool(re.match(x, printed))


def nr(line):
    for x in range(1, len(line) + 1):
        for p in permutations(colors, x):
            order = "".join(p)
            if works(line, order):
                return x
        for p in product(colors, repeat=x):
            order = "".join(p)
            if works(line, order):
                return x

count = 8139
for line in lines:
    count += nr(line)

print("Part 1:", count)

barcode = "".join(lines)

def nr_fast(line):
    for p in range(1, len(line) + 1):
        ok = True
        for start in range(p):
            known = {ch for ch in line[start::p] if ch != '?'}
            if len(known) > 1:
                ok = False
                break
        if ok:
            return p

print("Part 1:", nr_fast(barcode))