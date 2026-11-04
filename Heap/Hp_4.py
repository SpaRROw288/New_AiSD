import sys

class MaxHeap:
    def __init__(self):
        self.heap = []

    def swap_el(self, i, p):
        self.heap[i], self.heap[p] = self.heap[p], self.heap[i]

    def sift_up(self, i):
        while i > 0:
            p = (i - 1) // 2 
            if self.heap[i] > self.heap[p]:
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
            if right < n and self.heap[right] > self.heap[left]:
                j = right 
            if self.heap[i] >= self.heap[j]:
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
    
    def clear(self):
        self.heap.clear()
    
    def is_empty(self):
        return len(self.heap) == 0


def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
        
    h = MaxHeap()
    out = []
    
    i = 0
    while i < len(data):
        cmd = data[i]
        i += 1
        

        if cmd == b"CLEAR":
            h.clear()
        elif cmd == b"ADD":
            val = int(data[i])
            i += 1
            h.insert(val)
        elif cmd == b"EXTRACT":
            if h.is_empty():
                out.append("CANNOT")
            else:
                out.append(str(h.extract()))
                

    sys.stdout.write('\n'.join(out))

if __name__ == '__main__':
    solve()