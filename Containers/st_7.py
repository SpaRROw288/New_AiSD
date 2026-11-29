class Stack:
    def __init__(self):
        self.data = []

    def push(self, n):
        self.data.append(n)

    def pop(self):
        if not self.is_empty():
            return self.data.pop()

    def back(self):
        if not self.is_empty():
            return self.data[-1]

    def is_empty(self):
        return len(self.data) == 0


def main():
    n = int(input())
    wagons = []
    for _ in range(n):
        wagons.extend(map(int, input().split()))

    stack = Stack()
    expected = 1

    for wagon in wagons:
        if wagon == expected:
            expected += 1
        else:
            stack.push(wagon)
            
        while not stack.is_empty() and stack.back() == expected:
            stack.pop()
            expected += 1

    if stack.is_empty():
        print("YES")
    else:
        print("NO")

main()