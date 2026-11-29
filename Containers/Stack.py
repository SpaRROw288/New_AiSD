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