
class Var:
    def __init__(self, label, count):
        self.label = label
        self.count = count

    def mul(self, scalar):
        return Var(self.label, self.count * scalar)

class Coord:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def add(self, other):
        return Coord(self.x + other.x, self.y + other.y)

    def sub(self, other):
        return Coord(self.x - other.x, self.y - other.y)

    def mul(self, scalar):
        return Coord(self.x * scalar, self.y * scalar)

    def div(self, scalar):
        return Coord(self.x / scalar, self.y / scalar)

    def __repr__(self) -> str:
        return str((self.x, self.y))

class Eq:
    def __init__(self, num, count_per_label):
        self.num = Coord(num.x, num.y)
        self.count_per_label = dict(count_per_label)

        to_remove = []
        for (label, count) in self.count_per_label.items():
            if count == 0:
                to_remove.append(label)

        for label in to_remove:
            self.count_per_label.pop(label)

    @staticmethod
    def from_left_right(left, right):
        equals_zero = left
        for e in right:
            equals_zero.append(e.mul(-1))

        num = Coord(0, 0)
        count_per_label = {}

        for e in equals_zero:
            if isinstance(e, Coord):
                num = num.add(e)
            elif isinstance(e, Var):
                if e.label not in count_per_label:
                    count_per_label[e.label] = 0
                count_per_label[e.label] += e.count

        return Eq(num, count_per_label)

    def shared_labels(self, other):
        result = []
        for label in self.count_per_label.keys():
            for other_label in other.count_per_label.keys():
                if label == other_label:
                    result.append(label)
        return result

    def eliminate(self, other, label):
        if label not in self.count_per_label or label not in other.count_per_label:
            raise Exception("Label is not shared by equations")

        my_count = self.count_per_label[label]
        other_count = other.count_per_label[label]

        scalar = other_count / my_count

        scaled_count_per_label = {}
        for (l, c) in self.count_per_label.items():
            scaled_count_per_label[l] = c * scalar
        scaled_num = self.num.mul(scalar)

        return other.sub(Eq(scaled_num, scaled_count_per_label))

    def sub(self, other):
        result_count_per_label = dict(self.count_per_label)
        for (label, count) in other.count_per_label.items():
            if label in result_count_per_label:
                result_count_per_label[label] -= count
            else:
                result_count_per_label[label] = -count

        return Eq(self.num.sub(other.num), result_count_per_label)

    def extract_value(self, resolved):
        unknown = list(filter(lambda label: label not in resolved, self.count_per_label.keys()))
        if 1 < len(unknown) or 0 == len(unknown):
            return False

        unknown = unknown[0]
        total = self.num
        for (label, count) in self.count_per_label.items():
            if label == unknown:
                continue

            total = total.add(resolved[label].mul(count))

        value_of_unknown = total.mul(-1).div(self.count_per_label[unknown])
        resolved[unknown] = value_of_unknown
        return True

    def __repr__(self) -> str:
        return str({ 'num': self.num, 'count_per_label': self.count_per_label })

def parse_equation(line):
    if "is at" in line:
        parts = line.split(" is at ")
        label = parts[0]
        coordinate = parts[1].split(",")
        coordinate = (int(coordinate[0]), int(coordinate[1]))

        return Eq.from_left_right([Var(label, 1)], [Coord(coordinate[0], coordinate[1])])
    elif "between" in line:
        parts = line.split(" is between ")
        label = parts[0]
        between = parts[1].split(" and ")

        l1 = label
        l2 = between[0]
        l3 = between[1]

        return Eq.from_left_right([Var(l1, 2)], [Var(l2, 1), Var(l3, 1)])
    else:
        parts = line.split(" is ")
        label = parts[0]
        remaining = parts[1].split(" from ")
        offset = remaining[0].split(",")
        offset = (int(offset[0]), int(offset[1]))
        other_label = remaining[1]

        return Eq.from_left_right([Var(label, 1)], [Var(other_label, 1), Coord(offset[0], offset[1])])

equations = []
with open("input7.txt", "r") as f:
    for line in f.readlines():
        line = line.strip()
        equation = parse_equation(line)
        equations.append(equation)

labels = set()
for equation in equations:
    for label in equation.count_per_label.keys():
        labels.add(label)

resolved = {}
keep = []

lr = None
while 'X' not in resolved:
    new = lr == len(resolved)
    lr = len(resolved)

    for equation in equations:
        if not equation.extract_value(resolved):
            keep.append(equation)

    if new:
        new_equations = []
        for i, e1 in enumerate(equations):
            for j, e2 in enumerate(equations):
                if i == j:
                    continue
                for label in e1.shared_labels(e2):
                    eliminated = e1.eliminate(e2, label)
                    new_equations.append(eliminated)
        equations.extend(new_equations)

    print(f"resolved: {len(resolved)} from: {len(labels)}")

print(resolved['X'])

# resolved = { 'y': Coord(2, 5)}
# e = Eq([Var('x', 1), Var('y', 2)], [Coord(4, 11)])
# if e.extract_value(resolved):
#     print(resolved)

