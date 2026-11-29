from collections import deque

class Deque:
    def __init__(self):
        self.data = deque()

    def push_front(self, n):
        self.data.appendleft(n)

    def push_back(self, n):
        self.data.append(n)

    def pop_front(self):
        if self.is_empty():
            return None
        return self.data.popleft()

    def pop_back(self):
        if self.is_empty():
            return None
        return self.data.pop()

    def front(self):
        if self.is_empty():
            return None
        return self.data[0]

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
    deq = Deque()
    
    while True:
        try:
            line = input().strip()
        except EOFError:
            break
            
        if not line:
            continue

        parts = line.split()
        command = parts[0]

        if command == "push_front":
            deq.push_front(int(parts[1]))
            print("ok")
        elif command == "push_back":
            deq.push_back(int(parts[1]))
            print("ok")
        elif command == "pop_front":
            res = deq.pop_front()
            print("error" if res is None else res)
        elif command == "pop_back":
            res = deq.pop_back()
            print("error" if res is None else res)
        elif command == "front":
            res = deq.front()
            print("error" if res is None else res)
        elif command == "back":
            res = deq.back()
            print("error" if res is None else res)
        elif command == "size":
            print(deq.size())
        elif command == "clear":
            deq.clear()
            print("ok")
        elif command == "exit":
            print("bye")
            break

main()