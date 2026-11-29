class Stack:
    def __init__(self):
        self.data = []

    def push(self, n):
        self.data.append(n)

    def pop(self):
        return self.data.pop()

    def back(self):
        return self.data[-1]

    def size(self):
        return len(self.data)

    def clear(self):
        self.data.clear()

    def is_empty(self):
        return len(self.data) == 0


def main():
    stack = Stack()
    
    while True:
        try:
            line = input().strip()
        except EOFError:
            break
            
        if not line:
            continue

        parts = line.split()
        command = parts[0]

        if command == "push":
            stack.push(int(parts[1]))
            print("ok")
            
        elif command == "pop":
            if stack.is_empty():
                print("error")
            else:
                print(stack.pop())
                
        elif command == "back":
            if stack.is_empty():
                print("error")
            else:
                print(stack.back())
                
        elif command == "size":
            print(stack.size())
            
        elif command == "clear":
            stack.clear()
            print("ok")
            
        elif command == "exit":
            print("bye")
            break

main()