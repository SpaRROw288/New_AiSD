import sys 


class MaxHeap:
    def __init__(self):
        self.heap = []



    def swap_el(self, i, p):
        self.heap[i], self.heap[p] = self.heap[p], self.heap[i]


    def sif_up(self, i):
        while i > 0:
            p = (i - 1) // 2 
            if self.heap[i] > self.heap[p]:
                self.swap_el(i, p)
                i = p
            else:
                break


    def sif_down(self, i):
        n = len(self.heap)
        while (2 * i) + 1 < n:
            left = 2 * i + 1
            right = 2 * i + 2
            j = left
            if right < n and self.heap[right] > self.heap[left]:
                j = right 
            if self.heap[i] >= self.heap[j]:
                break
            self.swap_el(i,j)
            i = j 


    def insert(self, x: int):
        self.heap.append(x)
        self.sif_up(len(self.heap) - 1)


    def extract(self):
        removed = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()

        if self.heap:
            self.sif_down(0)
        return removed
    
    def is_empty(self):
        return len(self.heap) == 0


def solve():
    """Читает команды из stdin, выполняет их и выводит результат."""
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    idx = 1
    h = MaxHeap()
    out = []  # буфер для вывода

    for _ in range(n):
        cmd = int(data[idx])
        idx += 1
        if cmd == 0:
            val = int(data[idx])
            idx += 1
            h.insert(val)
        elif cmd == 1:
            out.append(str(h.extract()))

    # Выводим весь буфер за один раз (быстрее, чем print в цикле)
    sys.stdout.write('\n'.join(out))


if __name__ == '__main__':
    solve()

            