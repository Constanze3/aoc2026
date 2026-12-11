
from typing import List, Tuple


class Instruction:
    operation: Tuple[str, int]
    condition: Tuple[str, int] | None

    def __init__(self, text: str) -> None:
        sides = [s.strip() for s in text.split('=')]
        parts = [p.strip() for p in sides[1].split('if')]

        operation_text = parts[0].split(' ')
        operator = operation_text[1]
        if operator == '+':
            self.operation = (operator, int(operation_text[2]))
        elif operator == '-':
            self.operation = (operator, int(operation_text[0]))
        else:
            raise Exception('Unknown operator')

        if 1 < len(parts):
            condition_text = parts[1].split()
            self.condition = (condition_text[1], int(condition_text[2]))
        else:
            self.condition = None

    def apply(self, register: int) -> int:
        should_apply = True
        if self.condition:
            if self.condition[0] == '<' and register > self.condition[1]:
                should_apply = False
            elif self.condition[0] == '>' and register < self.condition[1]:
                should_apply = False

        if should_apply:
            if self.operation[0] == '+':
                return register + self.operation[1]
            elif self.operation[0] == '-':
                return self.operation[1] - register

        return register

    def __str__(self) -> str:
        return repr(self)

    def __repr__(self) -> str:
        return f"Instruction(operation={self.operation}, condition={self.condition})"

instructions: List[Instruction] = []
with open('input11.txt', 'r') as f:
    for line in f.readlines():
        instructions.append(Instruction(line.strip()))

acc = 2026
for instruction in instructions:
    acc = instruction.apply(acc)

print(acc)
