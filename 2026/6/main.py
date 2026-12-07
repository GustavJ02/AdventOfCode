#with open("mini-input.txt", "r") as file:
with open("input.txt", "r") as file:
    lines = file.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].strip()

adjecency_list = {}
for line in lines:
    node, edges = line.split("-")
    edges = edges.split(",")
    if node not in adjecency_list:
        adjecency_list[node] = set()
    for edge in edges:
        adjecency_list[node].add(edge)
        if edge not in adjecency_list:
            adjecency_list[edge] = set()
        adjecency_list[edge].add(node)
        
        
from collections import deque

def bfs(start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        for nb in adjecency_list[cur]:
            if nb not in dist:
                dist[nb] = dist[cur] + 1
                queue.append(nb)
    return dist

corners = [n for n in adjecency_list if len(adjecency_list[n]) == 2]
assert len(corners) == 4, corners

dists = [bfs(c) for c in corners]          # one distance map per corner
middle = [n for n in adjecency_list if len({d[n] for d in dists}) == 1]

print(middle)

import math
from fractions import Fraction as F

adj = adjecency_list
k = math.isqrt(len(adj))
assert k * k == len(adj)

# Step 1: local (row, col) for every light
A = corners[0]
dA = bfs(A)
B = next(c for c in corners if dA[c] == k - 1)   # corner on the same side as A
dB = bfs(B)
local = {n: ((dA[n] + dB[n] - (k - 1)) // 2,
             (dA[n] - dB[n] + (k - 1)) // 2) for n in adj}

# Step 2: solve real = M * local + t from three anchor lights
anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
(l1, p1), (l2, p2), (l3, p3) = [(local[i], p) for i, p in anchors.items()]

a, b = l2[0] - l1[0], l3[0] - l1[0]       # columns = local difference vectors
c, d = l2[1] - l1[1], l3[1] - l1[1]
det = a * d - b * c
inv = [[F(d, det), F(-b, det)], [F(-c, det), F(a, det)]]
dP = [[p2[0] - p1[0], p3[0] - p1[0]],
      [p2[1] - p1[1], p3[1] - p1[1]]]
M = [[sum(dP[i][t] * inv[t][j] for t in range(2)) for j in range(2)] for i in range(2)]

def to_real(n):
    r, col = local[n][0] - l1[0], local[n][1] - l1[1]
    return tuple(int(p1[i] + M[i][0] * r + M[i][1] * col) for i in range(2))

print(M)
print(to_real("2026"))