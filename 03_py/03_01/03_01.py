PATH_FOLDER = "/home/fibonacci/new_partition/git/AoC/AoC_2026/03_py/03_01/"

def search_square(submap, size_submap):
    found_squares = 0
    for i in range(1, size_submap):
        square_found = True
        square_found &= submap[0][i]
        square_found &= submap[i][0]
        square_found &= submap[i][i]
        found_squares += (1 if square_found else 0)
    if square_found:
        print_map(submap)
    return found_squares

def print_map(map):
    for row in map:
        for pos in row:
            print('#' if pos else '.', end="")
        print()
    print()


with open(PATH_FOLDER + 'input.txt') as f:
    lines = f.readlines()

SIZE = len(lines)

map =  [[False]*SIZE for _ in range(SIZE)]

for idx_row, row in enumerate(lines):
    for idx_column, pos in enumerate(row):
        if pos == "#":
            map[idx_row][idx_column] = True

square_count = 0

for idx_row, row in enumerate(map):
    for idx_column, pos in enumerate(row):
        if pos:
            size_submap = min(SIZE - idx_row, SIZE - idx_column)
            if size_submap > 1:
                submap = [row[idx_column:idx_column+size_submap] for row in map[idx_row:idx_row+size_submap]]
                square_count += search_square(submap, size_submap)

print(square_count)