class Stack:
    def __init__(self):
        self.data = []

    def push(self, n):
        self.data.append(n)

    def pop(self):
        return self.data.pop()

    def is_empty(self):
        return len(self.data) == 0


def main():
    line = input().strip()
    tokens = line.split()
    stack = Stack()

    for token in tokens:
        if token not in ('+', '-', '*'):
            stack.push(int(token))
        else:
            dig_1 = stack.pop()
            dig_2 = stack.pop()

            match token:
                case '+':
                    stack.push(dig_1 + dig_2)
                case '-':
                    stack.push(dig_2 - dig_1)
                case '*':
                    stack.push(dig_1 * dig_2)

    print(stack.pop())

main() 