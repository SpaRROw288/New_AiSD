import sys

def main():
    sys.setrecursionlimit(200000)
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])
    
    adj = [[] for _ in range(n + 1)]
    idx = 2
    for _ in range(m):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        idx += 2
        adj[u].append(v)
        adj[v].append(u)

    visited = [False] * (n + 1)
    components = []

    def dfs(v, comp):
        visited[v] = True
        comp.append(v)
        for u in adj[v]:
            if not visited[u]:
                dfs(u, comp)

    for i in range(1, n + 1):
        if not visited[i]:
            comp = []
            dfs(i, comp)
            components.append(comp)

    print(len(components))
    for comp in components:
        print(len(comp))
        print(*(comp))

if __name__ == '__main__':
    main()

import sys

# Увеличиваем лимит рекурсии для глубоких графов (до 100000)
sys.setrecursionlimit(200000)

def solve():
    # Быстрый ввод всех данных разом
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    m = int(input_data[1])
    
    # Создаем список смежности
    adj = [[] for _ in range(n)]
    
    idx = 2
    for _ in range(m):
        u = int(input_data[idx]) - 1 # Переводим в 0-индексацию
        v = int(input_data[idx+1]) - 1
        idx += 2
        adj[u].append(v)
        adj[v].append(u)
        
    visited = [False] * n
    components = [] # Здесь будем хранить списки вершин каждой компоненты
    
    # Итеративный DFS через стек (безопаснее для глубоких графов)
    def dfs_iterative(start_node):
        component = []
        stack = [start_node]
        visited[start_node] = True
        
        while stack:
            v = stack.pop()
            component.append(v + 1) # Возвращаем 1-индексацию для вывода
            
            for neighbor in adj[v]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)
        return component

    # Перебираем все вершины, чтобы найти все компоненты
    for i in range(n):
        if not visited[i]:
            comp = dfs_iterative(i)
            # Сортируем вершины в компоненте (часто требуется по условию)
            comp.sort() 
            components.append(comp)
            
    # --- ВЫВОД РЕЗУЛЬТАТА ---
    print(len(components)) # Первая строка - количество компонент
    
    for comp in components:
        print(len(comp))           # Количество вершин в компоненте
        print(*(comp))             # Сами вершины через пробел

if __name__ == "__main__":
    solve()