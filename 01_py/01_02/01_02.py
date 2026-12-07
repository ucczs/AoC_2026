class Thing:
    def __init__(self, id, count):
        self.id = id
        self.count = count

    def __repr__(self):
        return f"id={self.id},count={self.count}"


def main():
    with open('/home/fibonacci/new_partition/git/AoC/AoC_2026/01_py/01_01/input.txt') as f:
    # with open('/home/fibonacci/new_partition/git/AoC/AoC_2026/01_py/01_01/test.txt') as f:
        ids = f.readlines()

    MAX_VAL = 1000

    id_count = []
    for i in range(MAX_VAL): 
        id_count.append(Thing(i,0))

    for id in ids:
        id_count[int(id.strip())].count += 1

    sorted_list = sorted(id_count, key=lambda x: (x.count if x.count > 0 else 99999))

    result = 1
    for top in sorted_list[:3]:
        print(top)
        result *= top.id

    print(result)


if __name__ == "__main__":
    main()