import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    m = int(input_data[1])
    
    INF = float('inf')
    dist = [[INF] * n for _ in range(n)]
    
    # Инициализация: расстояние до самого себя = 0
    for i in range(n):
        dist[i][i] = 0
        
    idx = 2
    for _ in range(m):
        u = int(input_data[idx]) - 1
        v = int(input_data[idx+1]) - 1
        w = int(input_data[idx+2])
        idx += 3
        # Граф неориентированный, добавляем в обе стороны.
        # Если между вершинами уже есть ребро, берем минимальное (в условии не сказано,
        # но на всякий случай берем min).
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w
            
    # Алгоритм Флойда-Уоршелла
    for k in range(n):
        for i in range(n):
            if dist[i][k] == INF:
                continue
            for j in range(n):
                if dist[k][j] == INF:
                    continue
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    
    best_building = -1
    best_max_dist = INF
    
    # Ищем здание с минимальным максимальным расстоянием
    for i in range(n):
        max_dist_from_i = 0
        reachable = True
        
        for j in range(n):
            if i == j:
                continue
            if dist[i][j] == INF:
                # Если хотя бы одно здание недостижимо, это не подходит
                reachable = False
                break
            if dist[i][j] > max_dist_from_i:
                max_dist_from_i = dist[i][j]
                
        # Если все здания достижимы и максимальное расстояние меньше текущего лучшего
        if reachable and max_dist_from_i < best_max_dist:
            best_max_dist = max_dist_from_i
            best_building = i + 1 # Переводим в 1-индексацию
            
    # Выводим номер здания (если подходящего нет, выведет -1)
    print(best_building)

if __name__ == "__main__":
    solve()