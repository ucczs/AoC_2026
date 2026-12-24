PATH = "/home/fibonacci/new_partition/git/AoC/AoC_2026/04_py/04_02/"

def split_in_chunks(chunk_size, list_in):
    splitted = []

    list_to_split = list_in
    missing_count = chunk_size - (len(list_in) % chunk_size)
    if missing_count != chunk_size:
        list_to_split = list_to_split + ("." * missing_count)

    for i in range(0, len(list_in), chunk_size):
        splitted.append(list_to_split[i:i + chunk_size])
    return splitted

def all_match(splitted):
    inverted = list(zip(*splitted))
    for group in inverted:
        unique = list(set(group))
        if len(unique) == 1 or (len(unique) == 2 and "." in unique):
            pass
        else:
            return False
    return True

def main():
    with open(PATH + 'input.txt') as f:
    # with open(PATH + 'test_16.txt') as f:
        lines = f.readlines()

    count = 0

    full_line = ""
    for line_ in lines:
        full_line += line_.strip()

    full_line = full_line.replace("?", ".").strip()
    for chunk_size in range(1, len(full_line)):
        splitted = split_in_chunks(chunk_size, full_line)
        if all_match(splitted):
            count += len(splitted[0])
            break
    else:
        count += len(full_line)
    print(count)


if __name__ == "__main__":
    main()
