import math

PATH = "/home/fibonacci/new_partition/git/AoC/AoC_2026/05_py/05_01/"


all_vals = [0]

class Instruction:
    def __init__(self, instr):
        instr = instr.replace("[", "").replace("]", "")
        self.op     = None
        self.val1   = None
        self.val2   = None

        if instr == "oct":
            self.op = "oct"
        elif instr == "bksp":
            self.op = "bksp"
        elif "->" in instr:
            self.op = "->"
            self.val1 = int(instr.split("->")[0])
            self.val2 = int(instr.split("->")[1])
        elif "*" in instr:
            self.op = "*"
            self.val1 = int(instr.split("*")[1])
        elif "/" in instr:
            self.op = "/"
            self.val1 = int(instr.split("/")[1])
        else:
            self.op = "&"
            self.val1 = int(instr)

    def __str__(self):
        return f"op={self.op}, val1={self.val1}, val2={self.val2}"


class Node:
    def __init__(self, value, level):
        self.value = value
        self.next_nodes = []
        self.level = level

    def __str__(self):
        res = f"value={self.value}"
        for node in self.next_nodes:
            res += "\n" + "\t"*node.level + f"{node}"
        return(res)

    def apply_instr(self, instructions, level):
        for instr in instructions:
            if self.value == 0:
                if instr.op not in ["->", "&"]:
                    continue

            if instr.op == "->" and str(instr.val1) not in str(self.value):
                continue

            if instr.op == "&":
                new_val = int(str(self.value) + str(instr.val1))
            elif instr.op == "oct":
                new_val = int(oct(self.value).replace("0o", ""))
            elif instr.op == "bksp":
                new_val = int(str(self.value)[:-1]) if self.value > 9 else 0
            elif instr.op == "->":
                if str(instr.val1) in str(self.value):
                    new_val = int(str(self.value).replace(str(instr.val1), str(instr.val2)))
                else:
                    new_val = self.val
            elif instr.op == "*":
                new_val = self.value * instr.val1
            elif instr.op == "/":
                new_val = math.floor(self.value / instr.val1)
            else:
                assert False

            all_vals.append(new_val)
            new_node = Node(new_val, level)
            new_level = level + 1
            if level < 3:
                new_node.apply_instr(instructions, new_level)
            self.next_nodes.append(new_node)


def main():
    # with open(PATH + 'test_4268.txt') as f:
    with open(PATH + 'input.txt') as f:
        lines = f.readlines()

    instructions_str = lines[0].strip().split(" ")

    instructions = []
    for instr_str in instructions_str:
        instr = Instruction(instr_str)
        instructions.append(instr)
        print(instr)

    root = Node(0, 0)
    root.apply_instr(instructions, 1)

    print(root)
    print(sum(list(set(all_vals))))




if __name__ == "__main__":
    main()
