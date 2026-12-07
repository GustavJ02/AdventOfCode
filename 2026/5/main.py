#with open("mini-input.txt", "r") as file:
with open("input.txt", "r") as file:
    lines = file.readlines()

for i in range(len(lines)):
    lines[i] = lines[i].strip()

buttons = [b.strip("[]") for b in lines[0].split(" ")]   # "[*9]" -> "*9"

def press(v, b):
    s = str(v)
    if b == "oct":
        return int(oct(v)[2:])                 # oct(123) == '0o173'
    if b == "bksp":
        return int(s[:-1]) if len(s) > 1 else 0
    if b.startswith("*"):
        return v * int(b[1:])
    if b.startswith("/"):
        return v // int(b[1:])                 # floor division = "rounded down"
    if "->" in b:
        a, c = b.split("->")
        return int(s.replace(a, c))            # int() also handles results like "000"
    # plain digit button: append, or replace a lone 0
    return int(b) if v == 0 else int(s + b)

seen = {0}          # 0 is reachable with no presses
frontier = {0}
for _ in range(3):
    frontier = {press(v, b) for v in frontier for b in buttons}
    seen |= frontier

print(sum(seen))

seen = {0}
frontier = [0]
while frontier:
    nxt = []
    for v in frontier:
        for b in buttons:
            n = press(v, b)
            if n <= 9999 and n not in seen:   # over 4 digits = button does nothing
                seen.add(n)
                nxt.append(n)
    frontier = nxt                            # only new values need expanding

print(sum(seen))