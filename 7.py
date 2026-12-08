
class Instruction:
    def __init__(self, kind, label, data):
        self.kind = kind
        self.label = label
        self.data = data

        if kind == "absolute":
            self.dependencies = []
        elif kind == "between":
            self.dependencies = self.data["between"]
        elif kind == "relative":
            self.dependencies = [self.data["other_label"]]
        elif kind == "repeat":
            self.dependencies = [self.data["from"], self.data["to"]]
        else:
            raise Exception(f"Invalid instruction kind: {kind}")

    def perform(self, resolved):
        if self.kind == "absolute":
            return self.data["coordinate"]
        elif self.kind == "between":
            between = self.data["between"]
            p1 = resolved[between[0]]
            p2 = resolved[between[1]]
            return (int(p1[0] / 2 + p2[0] / 2), int(p1[1] / 2 + p2[1] / 2))
        elif self.kind == "relative":
            other_label = self.data["other_label"]
            offset = self.data["offset"]
            p = resolved[other_label]
            return (p[0] + offset[0], p[1] + offset[1])
        elif self.kind == "repeat":
            from_label = self.data["from"]
            to_label = self.data["to"]
            p1 = resolved[from_label]
            p2 = resolved[to_label]
            offset = (p2[0] - p1[0], p2[1] - p1[1])
            return (p2[0] + offset[0], p2[1] + offset[1])
        else:
            raise Exception("Unreachable")

    def __str__(self) -> str:
        return str({
            'kind': self.kind,
            'label': self.label,
            'data': self.data,
            'dependencies': self.dependencies
        })

    def __repr__(self) -> str:
        return self.__str__()


def parse_instruction(line):
    if "is at" in line:
        parts = line.split(" is at ")
        label = parts[0]
        coordinate = parts[1].split(",")
        coordinate = (int(coordinate[0]), int(coordinate[1]))
        return [ Instruction("absolute", label, { "coordinate": coordinate }) ]
    elif "between" in line:
        parts = line.split(" is between ")
        label = parts[0]
        between = parts[1].split(" and ")

        l1 = label
        l2 = between[0]
        l3 = between[1]

        return [
            Instruction("repeat", l2, { "from": l3, "to": l1 }),
            Instruction("repeat", l3, { "from": l2, "to": l1}),
            Instruction("between", label, { "between": between })
        ]
    else:
        parts = line.split(" is ")
        label = parts[0]
        remaining = parts[1].split(" from ")
        offset = remaining[0].split(",")
        offset = (int(offset[0]), int(offset[1]))
        inverted_offset = (-offset[0], -offset[1])
        other_label = remaining[1]
        return [
            Instruction("relative", label, { "other_label": other_label, "offset": offset }),
            Instruction("relative", other_label, { "other_label": label, "offset": inverted_offset})
        ]

instruction_list = []
instructions = {}
with open("input7.txt", "r") as f:
    for line in f.readlines():
        line = line.strip()
        instructions_for_line = parse_instruction(line)
        for instruction in instructions_for_line:
            if not instruction.label in instructions:
                instructions[instruction.label] = []
            instructions[instruction.label].append(instruction)
            instruction_list.append(instruction)


instruction_counts = {}
for kind in ["absolute", "between", "relative", "repeat"]:
    instruction_counts[kind] = 0

resolved = { X: (0, 0)}
resolved_count = None
while resolved_count != len(resolved):
    resolved_count = len(resolved)
    for (label, possible_instructions) in instructions.items():
        if label in resolved:
            continue

        for instruction in possible_instructions:
            if all([dependency in resolved for dependency in instruction.dependencies]):
                resolved[label] = instruction.perform(resolved)
                instruction_counts[instruction.kind] += 1

triangles = []

useful_instructions = []
for r in resolved.keys():
    for i in instructions[r]:
        for l in i.dependencies:
            if l not in resolved:
                useful_instructions.append(i)
                break

for i in useful_instructions:
    known = []
    for d in i.dependencies:
        if d in resolved:
            known.append(d)

    if 0 < len(known):
        raise Exception(f"something that could have been resolved was not resolved {known}, {resolved}")

xdeps = []

wow = set()

checked = []
to_check = ['X']
while len(to_check) > 0:
    l = to_check.pop(0)
    checked.append(l)

    dependency_sets = []
    for possibility in instructions[l]:
        deps = ",".join([f"\033[92m{dep}\033[0m" if dep in resolved else f"\033[91m{dep}\033[0m" for dep in possibility.dependencies])
        lc = f"\033[92m{l}\033[0m" if l in resolved else f"\033[91m{l}\033[0m"
        dependency_sets.append(f"{lc}<{possibility.kind}<{deps}")
        for d in possibility.dependencies:
            if d not in checked and d not in to_check:
                wow.add(d)
                to_check.append(d)

    xdeps.append(dependency_sets)

for depset in reversed(xdeps):
    print(" ".join(depset))

interesting_betweens = []
for instruction in instruction_list:
    if instruction.kind == "between":
        ends = instruction.data["between"]
        if not any(e in wow for e in ends):
            continue

        interesting_betweens.append(instruction)


# print(resolved)
print(len(resolved))
# print(len(instructions))
# print(instruction_counts)

