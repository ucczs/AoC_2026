# order = "roygbv"
order = "rvbgyo"
SIZE = 6

path = "/home/fibonacci/new_partition/git/AoC/AoC_2026/02_py/02_02/"
with open(path + 'input.txt') as f:
    lines = f.readlines()

program = lines[0].strip()

steps = 1

skipped = 0

for idx, color in enumerate(order):
    count = program.count(color)
    if count > 0:
        steps += (SIZE * count) - 1 - skipped
        skipped = 0
    else:
        skipped += 1


print(steps)