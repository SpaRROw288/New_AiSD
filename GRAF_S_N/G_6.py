import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    s = int(input_data[1]) - 1
    f = int(input_data[2]) - 1
    
    # Считываем матрицу смежности
    INF = float('inf')
    dist = [[INF] * n for _ in range(n)]
    
    idx = 3
    for i in range(n):
        for j in range(n):
            w = int(input_data[idx])
            idx += 1
            if i == j:
                dist[i][j] = 0
            elif w != -1:
                dist[i][j] = w
                
    # Алгоритм Флойда-Уоршелла
    for k in range(n):
        for i in range(n):
            for j in range(n):
                # Если путь через вершину k короче прямого пути из i в j
                if dist[i][k] != INF and dist[k][j] != INF:
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        
    if dist[s][f] == INF:
        print(-1)
    else:
        print(dist[s][f])

if __name__ == "__main__":
    solve()