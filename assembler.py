import sys
registers = {
    'r0': 0,
    'r1': 1,
    'r2': 2,
    'r3': 3,
    'r4': 4,
    'r5': 5,
    'in': 6,
    'out': 6,
    'io': 6
}


opcodes = {
    'imm': (0, 'i'),
    'copy': (64, 'sd'),
    'or':  (128 | 0, ''),
    'nand': (128 | 1, ''),
    'nor': (128 | 2, ''),
    'and': (128 | 3, ''),
    'add': (128 | 4, ''),
    'sub': (128 | 5, ''),

    'jmp': (192 | 1, ''),
    'jz': (192 | 2, ''),
    'jnz': (192 | 3, ''),
    'jlz': (192 | 4, ''),
    'jgez': (192 | 5, ''),
    'jlez': (192 | 6, ''),
    'jgz': (192 | 7, '')
}

def remove_comments(lines: list[str]) -> list[str]:
    result = []

    for line in lines:
        line = line.split(';', 1)[0]
        line = line.replace(',', '')
        line = line.strip()
        if len(line) == 0:
            continue
        result.append(line)

    return result

def remove_labels(lines: list[str]) -> tuple[list[str], dict]:
    labels_removed = []
    label_positions = {}
    for line in lines:
        before, sep, after = line.partition(":")
        after = after.strip()
        if sep != ':':
            labels_removed.append(before)
        else:
            label_positions[before.strip()] = len(labels_removed)
            if len(after) > 0:
                labels_removed.append(after)

    return (labels_removed, label_positions)


def assemble(lines: list[str]) -> list[int]:
    lines = remove_comments(lines)
    lines, labels = remove_labels(lines)
    result = []
    for line in lines:
        ops = line.split()
        value, args = opcodes[ops[0]]
        if len(args) >= len(ops):
            print(f"Too many arguments on {line}")
            sys.exit(1)
        if len(args) < len(ops) - 1:
            print(f"Too little arguments on {line}")
            sys.exit(1)
        for spec,arg in zip(args, ops[1:]):
            if spec == 'i':
                if arg in labels:
                    value = value | labels[arg]
                else:
                    value = value | int(arg, 0)
            elif spec == 's':
                value = value | (registers[arg] << 3)
            elif spec == 'd':
                value = value | registers[arg]
        result.append(value)
    return result


with open(sys.argv[1], "r", encoding="utf-8") as f:
    in_lines = f.readlines()
b = assemble(in_lines)
with open(sys.argv[2], "wb") as f:
    f.write(bytes(b))
