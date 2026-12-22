import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    
    # Считываем стоимости бензина в городах
    cost = []
    idx = 1
    for _ in range(n):
        cost.append(int(input_data[idx]))
        idx += 1
        
    m = int(input_data[idx])
    idx += 1
    
    # Строим список смежности
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = int(input_data[idx]) - 1
        v = int(input_data[idx+1]) - 1
        idx += 2
        # Вес ребра = стоимость бензина в городе, ОТКУДА мы выезжаем
        adj[u].append((v, cost[u]))
        adj[v].append((u, cost[v]))
        
    start = 0
    end = n - 1
    
    INF = float('inf')
    dist = [INF] * n
    dist[start] = 0
    
    pq = [(0, start)]
    
    while pq:
        d, v = heapq.heappop(pq)
        
        if d > dist[v]:
            continue
            
        if v == end:
            break
            
        for u, w in adj[v]:
            nd = d + w
            if nd < dist[u]:
                dist[u] = nd
                heapq.heappush(pq, (nd, u))
                
    if dist[end] == INF:
        print(-1)
    else:
        print(dist[end])

if __name__ == "__main__":
    solve()