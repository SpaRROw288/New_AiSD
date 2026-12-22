import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    start = int(input_data[1]) - 1
    end = int(input_data[2]) - 1
    
    r = int(input_data[3])
    
    # Строим список смежности для рейсов
    # adj[u] = список кортежей (время_отправления, время_прибытия, город_назначения)
    adj = [[] for _ in range(n)]
    
    idx = 4
    for _ in range(r):
        u = int(input_data[idx]) - 1
        t_start = int(input_data[idx+1])
        v = int(input_data[idx+2]) - 1
        t_end = int(input_data[idx+3])
        idx += 4
        adj[u].append((t_start, t_end, v))
        
    INF = float('inf')
    dist = [INF] * n
    dist[start] = 0 # Мария Ивановна в момент времени 0 находится в деревне d
    
    pq = [(0, start)]
    
    while pq:
        current_time, v = heapq.heappop(pq)
        
        if current_time > dist[v]:
            continue
            
        if v == end:
            break
            
        # Перебираем все рейсы из деревни v
        for t_start, t_end, u in adj[v]:
            # Уехать можно только если мы уже прибыли к моменту отправления
            if current_time <= t_start:
                if t_end < dist[u]:
                    dist[u] = t_end
                    heapq.heappush(pq, (t_end, u))
                    
    if dist[end] == INF:
        print(-1)
    else:
        print(dist[end])

if __name__ == "__main__":
    solve()