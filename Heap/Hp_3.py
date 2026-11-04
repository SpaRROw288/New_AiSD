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
            
            # Ищем МЕНЬШЕГО из детей
            if right < n and self.heap[right] < self.heap[left]:
                j = right 
                
            # Если родитель меньше или равен меньшему из детей - стоп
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
    
    def clear(self):
        self.heap.clear()
    
    def is_empty(self):
        return len(self.heap) == 0


def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    
    idx = 0
    h = MinHeap()
    out = []

    while idx < len(data):
        cmd = data[idx]
        idx += 1
        
        if cmd == "CLEAR":
            h.clear()
        elif cmd == "ADD":
            val = int(data[idx])
            idx += 1
            h.insert(val)
        elif cmd == "EXTRACT":
            if h.is_empty():
                out.append("CANNOT")
            else:
                out.append(str(h.extract()))

    sys.stdout.write('\n'.join(out))

if __name__ == '__main__':
    solve()