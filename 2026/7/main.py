#with open("mini-input.txt", "r") as file:
with open("input.txt", "r") as file:
    lines = file.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].strip()

directions = {}

for line in lines:
    target, directions_str = line.split(" is ",1)
    directions[target] = directions_str.strip()
    
    
class Coord:
    x: int
    y: int
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def add(self, other):
        return Coord(self.x + other.x, self.y + other.y)
    
    @classmethod
    def from_string(cls, s):
        x, y = map(int, s.split(","))
        return Coord(x, y)
    
    @classmethod
    def middle(cls, other1, other2):
        return Coord((other1.x + other2.x) // 2, (other1.y + other2.y) // 2)
    
    def __str__(self):
        return f"{self.x},{self.y}"

def find(target):
    if target not in directions:
        return None
    path = directions[target]
    
    if path.startswith("between"):
        x = path.split()
        a = find(x[1])
        b = find(x[3])
        if a is None or b is None:
            return None
        return Coord.middle(a, b)
    elif path.startswith("at"):
        x = path.split()
        return Coord.from_string(x[1])
    elif "from" in path:
        x = path.split()
        a = Coord.from_string(x[0])
        b = find(x[2])
        if a is None or b is None:
            return None
        return a.add(b)
    

print(find("SHOVEL"))

import re
import sympy as sp

parsed, names = [], set()
for line in lines:
    if not line:
        continue
    if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
        parsed.append(("at", m[1], (int(m[2]), int(m[3])))); names |= {m[1]}
    elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
        parsed.append(("from", m[1], m[4], (int(m[2]), int(m[3])))); names |= {m[1], m[4]}
    elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        parsed.append(("mid", m[1], m[2], m[3])); names |= {m[1], m[2], m[3]}

pos = {}
for axis in (0, 1):                                  # x and y are independent systems
    S = {n: sp.Symbol(f"{n}_{axis}") for n in names}
    eqs = []
    for p in parsed:
        if p[0] == "at":
            eqs.append(sp.Eq(S[p[1]], p[2][axis]))
        elif p[0] == "from":
            eqs.append(sp.Eq(S[p[1]], S[p[2]] + p[3][axis]))
        else:
            eqs.append(sp.Eq(2 * S[p[1]], S[p[2]] + S[p[3]]))
    sol = sp.solve(eqs, list(S.values()), dict=True)[0]
    for n in names:
        pos.setdefault(n, []).append(sol.get(S[n], S[n]))

print("X:", pos["X"])
fixed = {n: v for n, v in pos.items() if all(c.is_number for c in v)}
print(len(fixed), "of", len(names), "fixed")