import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    s = int(input_data[1]) - 1
    f = int(input_data[2]) - 1
    
    matrix = []
    idx = 3
    for _ in range(n):
        row = list(map(int, input_data[idx:idx+n]))
        matrix.append(row)
        idx += n
        
    INF = float('inf')
    dist = [INF] * n
    parent = [-1] * n
    dist[s] = 0
    
    pq = [(0, s)]
    
    while pq:
        d, v = heapq.heappop(pq)
        
        if d > dist[v]:
            continue
            
        if v == f:
            break
            
        for u in range(n):
            w = matrix[v][u]
            if w != -1 and w >= 0:
                nd = d + w
                if nd < dist[u]:
                    dist[u] = nd
                    parent[u] = v
                    heapq.heappush(pq, (nd, u))
                    
    if dist[f] == INF:
        print(-1)
    else:
        path = []
        curr = f
        while curr != -1:
            path.append(curr + 1)
            curr = parent[curr]
        path.reverse()
        print(*(path))

if __name__ == "__main__":
    solve()