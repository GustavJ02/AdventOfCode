with open("input.txt", "r") as file:
    lines = file.readlines()
    
counts = {}

for line in lines:
    input = line.strip()
    if input not in counts:
        counts[input] = 0
    counts[input] += 1

prod = 1
for input, count in sorted(counts.items(), key=lambda x: (-x[1], x[0]))[:3]:
    prod *= int(input)
    
print("Product of top 3 inputs:", prod)

prod = 1
for input, count in sorted(counts.items(), key=lambda x: (x[1], x[0]))[:3]:
    prod *= int(input)
    
print("Product of bottom 3 inputs:", prod)