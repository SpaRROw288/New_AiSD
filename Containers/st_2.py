class Stack:
    def __init__(self):
        self.data = []

    def push(self, n):
        self.data.append(n)

    def pop(self):
        if self.is_empty(): 
            return None 
        return self.data.pop()

    def back(self):
        if self.is_empty(): 
            return None 
        return self.data[-1]

    def size(self):
        return len(self.data)

    def clear(self):
        self.data.clear()

    def is_empty(self):
        return len(self.data) == 0

def main():
    s = input().strip()
    stack = Stack()
    pairs = {')': '(', ']': '[', '}': '{'}
    is_correct = True

    for char in s:
        if char in '([{':
            stack.push(char)
        elif char in ')]}':
            if stack.is_empty():
                is_correct = False
                break
            last_op = stack.pop()
            if last_op != pairs[char]:
                is_correct = False
                break 
    if is_correct and stack.is_empty():
        print("yes")
    else:
        print("no")

main()
