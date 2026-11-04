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

    def insert(self, item):
        self.heap.append(item)
        self.sift_up(len(self.heap) - 1)

    def extract(self):
        removed = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        if self.heap:
            self.sift_down(0)
        return removed

    def size(self):
        return len(self.heap)

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
        
    n = int(data[0])
    
    sizes = [0] * (n + 1) 
    machines = MinHeap()
    
    for i in range(1, n + 1):
        f = int(data[i])
        sizes[i] = f
        
        L = max(1000 - f, 1)
        machines.insert((L, i)) 
        
    current_time = 0
    current_pos = 1 
    
    while machines.size() > 0:
        t, idx = machines.extract()
        
        time_needed = abs(current_pos - idx)
        
        if current_time + time_needed > t:
            print(t)
            return
            
        current_time = t
        current_pos = idx
        
        f = sizes[idx]
        L = max(1000 - f, 1)
        next_t = t + L
        sizes[idx] = f + 1 
        
        machines.insert((next_t, idx))

if __name__ == '__main__':
    solve()