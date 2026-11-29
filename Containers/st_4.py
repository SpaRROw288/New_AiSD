class Queue:
    def __init__(self):
        self.data = [] 

    def push(self, n):
        self.data.append(n)

    def pop(self):
        if self.is_empty(): 
            return None 
        return self.data.pop(0) 

    def front(self):
        if self.is_empty(): 
            return None 

        return self.data[0]

    def size(self):
        return len(self.data)

    def clear(self):
        self.data.clear()

    def is_empty(self):
        return len(self.data) == 0


def main():
    q = Queue()
    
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
            q.push(int(parts[1]))
            print("ok")
        elif command == "pop":
            res = q.pop()
            if res is None:
                print("error")
            else:
                print(res)
        elif command == "front":
            res = q.front()
            if res is None:
                print("error")
            else:
                print(res)
        elif command == "size":
            print(q.size())
        elif command == "clear":
            q.clear()
            print("ok")
        elif command == "exit":
            print("bye")
            break

main()