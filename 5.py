from os import path, pathsep
import sys

class FancyMicrowave:
    def __init__(self, display = 0):
        self.display = display

    def append(self, A):
        if self.display == 0:
            self.display = A
        else:
            self.display = self.display * 10 + A

    def multiply(self, A):
        self.display *= A

    def divide(self, A):
        self.display //= A

    def replace_digits(self, A, B):
        display_str = str(self.display)
        new_display = 0
        for i in range(len(display_str)):
            digit = int(display_str[len(display_str) - 1 - i])
            if digit == A:
                digit = B
            new_display += (10 ** i) * digit
        self.display = new_display

    def oct(self):
        new_display = 0

        i = 0
        x = self.display
        while x > 0:
            new_display += (10 ** i) * (x % 8)
            x //= 8
            i += 1

        self.display = new_display

    def bksp(self):
        self.display //= 10

class Button:
    def __init__(self, label):
        self.label = label

    def apply(self, microwave):
        label = self.label[1:-1]
        if label == "oct":
            microwave.oct()
        elif label == "bksp":
            microwave.bksp()
        elif "->" in label:
            [A, B] = label.split("->")
            microwave.replace_digits(int(A), int(B))
        elif label[0] == "*":
            microwave.multiply(int(label[1:]))
        elif label[0] == "/":
            microwave.divide(int(label[1:]))
        else:
            microwave.append(int(label))

buttons = []
with open("input5.txt", "r") as f:
    for button_label in f.readline().strip().split(" "):
        buttons.append(Button(button_label))

queue = [ 0 ]
graph = { }
paths = { 0: [] }

while len(queue) > 0:
    new_node = queue.pop()
    graph[new_node] = []
    for button in buttons:
        path = paths[new_node] + [button.label]

        microwave = FancyMicrowave(new_node)
        button.apply(microwave)
        value = microwave.display

        if 4 < len(str(value)):
            continue

        if value not in paths or len(paths[value]) > len(path):
            paths[value] = path

        graph[new_node].append((button.label, value))
        if value not in graph and value not in queue:
            queue.append(value)

total = 0
for path in paths.items():
    total += path[0]
