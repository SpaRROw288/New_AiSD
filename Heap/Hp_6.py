import sys

class MinHeap:
    def __init__(self):
        self.heap = []

    def swap_el(self, i, p):
        self.heap[i], self.heap[p] = self.heap[p], self.heap[i]

    def sift_up(self, i):
        while i > 0:
            p = (i - 1) // 2 
            if self.heap[i] < self.heap[p]:
                self.swap_el(i, p)
                i = p
            else:
                break

    def sift_down(self, i):
        n = len(self.heap)
        while 2 * i + 1 < n:
            left = 2 * i + 1
            right = 2 * i + 2
            j = left
            if right < n and self.heap[right] < self.heap[left]:
                j = right 
            if self.heap[i] <= self.heap[j]:
                break
            self.swap_el(i, j)
            i = j 

    def insert(self, x: int):
        self.heap.append(x)
        self.sift_up(len(self.heap) - 1)

    def extract(self):
        removed = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        if self.heap:
            self.sift_down(0)
        return removed

    def peek(self):
        return self.heap[0]

    def size(self):
        return len(self.heap)

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
        
    n = int(data[0])
    if n == 0:
        print(0)
        return

    cargo = []
    idx = 1
    for _ in range(n):
        t = int(data[idx])
        l = int(data[idx+1])
        idx += 2
        cargo.append((t, l))
        
    cargo.sort()
    
    machines = MinHeap() 
    
    for t, l in cargo:

        if machines.size() > 0 and machines.peek() <= t:
            machines.extract()
            machines.insert(t + l)
        else:
            machines.insert(t + l)
            
    # Количество аппаратов = размер кучи
    print(machines.size())

if __name__ == '__main__':
    solve()