import math

PATH = "/home/fibonacci/new_partition/git/AoC/AoC_2026/05_py/05_02/"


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


def apply_instr(curr_val, instructions):
    new_vals = []
    for instr in instructions:
        if curr_val == 0:
            if instr.op not in ["->", "&"]:
                continue

        if instr.op == "->" and str(instr.val1) not in str(curr_val):
            continue

        if instr.op == "&":
            new_val = int(str(curr_val) + str(instr.val1))
        elif instr.op == "oct":
            new_val = int(oct(curr_val).replace("0o", ""))
        elif instr.op == "bksp":
            new_val = int(str(curr_val)[:-1]) if curr_val > 9 else 0
        elif instr.op == "->":
            if str(instr.val1) in str(curr_val):
                new_val = int(str(curr_val).replace(str(instr.val1), str(instr.val2)))
            else:
                new_val = self.val
        elif instr.op == "*":
            new_val = curr_val * instr.val1
        elif instr.op == "/":
            new_val = math.floor(curr_val / instr.val1)
        else:
            assert False

        if new_val > 9999:
            continue

        new_vals.append(new_val)
    return new_vals


def main():
    # with open(PATH + 'test_35332647.txt') as f:
    with open(PATH + 'input.txt') as f:
        lines = f.readlines()

    instructions_str = lines[0].strip().split(" ")

    instructions = []
    for instr_str in instructions_str:
        instr = Instruction(instr_str)
        instructions.append(instr)
        print(instr)

    new_numbers_list = []
    processed_numbers = []

    new_numbers_list.append(0)

    while len(new_numbers_list) > 0:
        new_numbers_tmp = []
        for numb in new_numbers_list:
            new_numbers_calc = apply_instr(numb, instructions)
            if numb not in processed_numbers:
                processed_numbers.append(numb)
            for new_number_calc in new_numbers_calc:
                if new_number_calc not in processed_numbers:
                    new_numbers_tmp.append(new_number_calc)
        new_numbers_list = new_numbers_tmp

    print(sum(processed_numbers))
    print(len(processed_numbers))



if __name__ == "__main__":
    main()
