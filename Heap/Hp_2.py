import sys

class MaxHeap:
    def __init__(self):
        self.heap = []

    def sift_up(self, i: int):
        while i > 0:
            p = (i - 1) // 2
            if self.heap[i] > self.heap[p]:
                self.heap[i], self.heap[p] = self.heap[p], self.heap[i]
                i = p
            else:
                break

    def sift_down(self, i: int):
        n = len(self.heap)
        while 2 * i + 1 < n:
            left = 2 * i + 1
            right = 2 * i + 2
            j = left
            if right < n and self.heap[right] > self.heap[left]:
                j = right
            if self.heap[i] >= self.heap[j]:
                break
            self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
            i = j

    def insert(self, x: int):
        self.heap.append(x)
        self.sift_up(len(self.heap) - 1)

    def extract(self) -> int:
        removed = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        if self.heap:
            self.sift_down(0)
        return removed

    def is_empty(self) -> bool:
        return len(self.heap) == 0


def solve():
    data = sys.stdin.read().split()
    if not data:
        return
        
    n = int(data[0])
    h = MaxHeap()
    
    for i in range(1, n + 1):
        h.insert(int(data[i]))
        
    sorted_desc = []
    while not h.is_empty():
        sorted_desc.append(h.extract())
        
    sorted_asc = sorted_desc[::-1]
    print(*sorted_asc)


if __name__ == '__main__':
    solve()