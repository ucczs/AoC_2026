PATH_FOLDER = "/home/fibonacci/new_partition/git/AoC/AoC_2026/03_py/03_02/"

def print_map(map):
    for row in map:
        for pos in row:
            print('#' if pos else '.', end="")
        print()
    print()

def print_outer_map(map):
    max_row = len(map)
    for idx_row, row in enumerate(map):
        max_colum = len(row)
        for idx_column, pos in enumerate(row):
            if idx_row == 0 or idx_column == 0 or idx_row == (max_row-1) or idx_column == (max_colum-1):
                print('#' if pos else '.', end="")
            else:
                print('.', end="")
        print()
    print()

def getBorderLine(map):
    first_row = map[0]
    last_column = [row[-1] for row in map]
    last_row = map[-1]
    first_column = [row[0] for row in map]

    border_line = first_row + last_column[1:-1] + last_row[::-1] + first_column[1:-1][::-1]

    return border_line

def search_submap(submap, print):
    found_squares = 0
    for i in range(2, len(submap)+1):
        subsubmap = [row[:i] for row in submap[:i]]
        found_squares += search_border(subsubmap, print)
    return(found_squares)

def search_border(submap, print):
    border_line = getBorderLine(submap)
    square_count = 0

    distance = len(submap)-1
    for start_idx in range(distance):
        idx_1 = start_idx
        idx_2 = idx_1 + distance
        idx_3 = idx_2 + distance
        idx_4 = idx_3 + distance
        found = border_line[idx_1] and border_line[idx_2] and border_line[idx_3] and border_line[idx_4]
        if found:
            square_count += 1
            if print:
                print_outer_map(submap)
                print(border_line)
                print(start_idx)
                print("*"*30)

    return square_count


with open(PATH_FOLDER + 'input.txt') as f:
    lines = f.readlines()

SIZE = len(lines)

map =  [[False]*SIZE for i in range(SIZE)]

for idx_row, row in enumerate(lines):
    for idx_column, pos in enumerate(row):
        if pos == "#":
            map[idx_row][idx_column] = True

square_count_total = 0

for idx_row, row in enumerate(map):
    if idx_row == (SIZE-1):
        continue
    for idx_column, pos in enumerate(row):
        if idx_column == (SIZE-1):
            continue
        size_submap = min(SIZE - idx_row, SIZE - idx_column)
        submap = [row[idx_column:idx_column+size_submap] for row in map[idx_row:idx_row+size_submap]]
        square_count_total += search_submap(submap, False)

print(square_count_total)
