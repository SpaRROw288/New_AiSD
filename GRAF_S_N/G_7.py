import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    
    INF = float('inf')
    dist = [[INF] * n for _ in range(n)]
    
    idx = 1
    for i in range(n):
        for j in range(n):
            w = int(input_data[idx])
            idx += 1
            dist[i][j] = w
            
    # Алгоритм Флойда-Уоршелла
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != INF and dist[k][j] != INF:
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        
    # Проверка на отрицательный цикл
    # Если после работы алгоритма на главной диагонали есть отрицательное число,
    # значит, существует цикл отрицательного веса.
    for i in range(n):
        if dist[i][i] < 0:
            print(-1)
            return
            
    # Ищем минимальный путь среди всех пар различных вершин
    min_path = INF
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] < min_path:
                min_path = dist[i][j]
                
    print(min_path)

if __name__ == "__main__":
    solve()