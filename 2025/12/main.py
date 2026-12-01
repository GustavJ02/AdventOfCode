#with open("mini-input.txt", "r") as file:
with open("input.txt", "r") as file:
    lines = file.readlines()

data = []
shapes = []

shape_index = 0

for i in range(len(lines)):
    lines[i] = lines[i].strip()
    if 'x' in lines[i]:
        key = lines[i].split(':')[0]
        value = lines[i].split(':')[1]
        value = [
            int(nr) for nr in value.split() if nr
        ]
        data.append((key, value))
    elif ':' in lines[i]:
        shape_index = int(lines[i].split(':')[0])
    elif "#" in lines[i] or '.' in lines[i]:
        if len(shapes) > shape_index:
            shapes[shape_index].append(list(lines[i]))
        else:
            shapes.append([list(lines[i])])

for i in range(len(shapes)):
    shapes[i] = sum([
        sum([c == '#' for c in part]) for part in shapes[i]
    ])
    continue

count_ok = 0
for size, values in data:
    print(f"{size}: {values}")
    grid = int(size.split('x')[0]) * int(size.split('x')[1])
    sum_s = 0
    for i in range(len(values)):
        sum_s += values[i] * shapes[i]
    #print(sum_s)
    if sum_s <= grid:
        count_ok += 1

print(f"Nr of ok: {count_ok}")
print(len(data))