#with open("mini-input.txt", "r") as file:
with open("input.txt", "r") as file:
    lines = file.readlines()

path = lines[0].strip()

roygbv = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

start = "r"

length = 0

for i in range(len(path)):
    distance = (roygbv[path[i]] - roygbv[start]) % 6
    if distance == 0:
        distance = 6
    #print(f"Distance from {start} to {path[i]}: {distance}")
    start = path[i]
    length += distance

print("Part 1:", length)
    
start = "r"

length = 0

order = "rvbgyo"

counter = {
    "r": 0,
    "o": 0,
    "y": 0,
    "g": 0,
    "b": 0,
    "v": 0
}

for char in path:
    counter[char] += 1

for i in range(len(path)):
    for char in order:
        if counter[char] > 0:
            distance = (roygbv[char] - roygbv[start]) % 6
            if distance == 0:
                distance = 6
            #print(f"Distance from {start} to {char}: {distance}")
            start = char
            length += distance
            counter[char] -= 1
            break

print("Part 2:", length)

order = "rvbgyo"

mod_path = sorted(path, key=lambda x: order.index(x))

start = "r"

length = 0

for i in range(len(mod_path)):
    distance = (roygbv[mod_path[i]] - roygbv[start]) % 6
    if distance == 0:
        distance = 6
    #print(f"Distance from {start} to {path[i]}: {distance}")
    start = mod_path[i]
    length += distance

print("Part 2 (alternative):", length)