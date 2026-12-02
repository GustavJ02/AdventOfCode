import re

with open("input.txt", "r") as f:
    lines = [ln.rstrip("\n") for ln in f]

regions = []          # list of (W, H, counts)
shape_grids = {}      # idx -> list[str] rows

i = 0
while i < len(lines):
    line = lines[i].strip()

    if not line:
        i += 1
        continue

    # Region line: e.g. 12x5: 1 0 1 0 2 2
    m = re.match(r"^(\d+)x(\d+):\s*(.*)$", line)
    if m:
        W = int(m.group(1))
        H = int(m.group(2))
        counts = [int(x) for x in m.group(3).split()] if m.group(3).strip() else []
        regions.append((W, H, counts))
        i += 1
        continue

    # Shape header: e.g. 4:
    m = re.match(r"^(\d+):\s*$", line)
    if m:
        idx = int(m.group(1))
        i += 1
        rows = []
        while i < len(lines) and lines[i].strip() != "":
            row = lines[i].strip()
            # Only accept rows made of . and #
            if not re.fullmatch(r"[.#]+", row):
                raise ValueError(f"Unexpected shape row: {row}")
            rows.append(row)
            i += 1
        shape_grids[idx] = rows
        continue

    raise ValueError(f"Unrecognized line: {line}")

# Build a dense shapes area list by max index
max_idx = max(shape_grids.keys())
shape_area = [0] * (max_idx + 1)
for idx, rows in shape_grids.items():
    shape_area[idx] = sum(ch == "#" for row in rows for ch in row)

# Sanity: all regions should specify counts for all shapes
for (W, H, counts) in regions:
    if len(counts) != len(shape_area):
        raise ValueError(
            f"Region {W}x{H} has {len(counts)} counts, but there are {len(shape_area)} shapes."
        )

count_ok = 0
for (W, H, counts) in regions:
    grid = W * H
    required = sum(c * shape_area[i] for i, c in enumerate(counts))
    if required <= grid:
        count_ok += 1

print("Area-only OK:", count_ok)
