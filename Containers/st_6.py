class Deque:
    def __init__(self):
        self.data = []

    def push_back(self, n):
        self.data.append(n)

    def pop_back(self):
        if not self.is_empty():
            return self.data.pop()

    def pop_front(self):
        if not self.is_empty():
            return self.data.pop(0)

    def front(self):
        if not self.is_empty():
            return self.data[0]

    def back(self):
        if not self.is_empty():
            return self.data[-1]

    def is_empty(self):
        return len(self.data) == 0


def main():
    n, k = map(int, input().split())
    data = list(map(int, input().split()))
    
    dq = Deque()
    

    for i in range(n):
        if not dq.is_empty() and dq.front() < i - k + 1:
            dq.pop_front()
            
        while not dq.is_empty() and data[dq.back()] > data[i]:
            dq.pop_back()
        dq.push_back(i)
        
        if i >= k - 1:
            print(data[dq.front()])

main()