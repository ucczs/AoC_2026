order = "roygbv"

SIZE = 6

path = "/home/fibonacci/new_partition/git/AoC/AoC_2026/02_py/02_01/"
with open(path + 'input.txt') as f:
    lines = f.readlines()

current_pos = "r"
steps_str = lines[0].strip()

for idx, color in enumerate(order):
    steps_str = steps_str.replace(color, str(idx+1))

current_pos = 1
steps = 0

for step in steps_str:
    dist = int(step) - current_pos
    current_pos = int(step)
    dist_norm = dist if (dist > 0) else (SIZE + dist)
    steps += dist_norm

print(steps)

