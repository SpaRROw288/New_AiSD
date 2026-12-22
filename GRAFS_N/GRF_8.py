import sys
from collections import deque

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    idx = 1
    matrix = []
    for _ in range(n):
        row = [int(x) for x in input_data[idx:idx+n]]
        matrix.append(row)
        idx += n
        
    start = int(input_data[idx]) - 1
    end = int(input_data[idx+1]) - 1


    q = deque([start])
    dist = [-1] * n
    parent = [-1] * n
    dist[start] = 0

    while q:
        v = q.popleft()
        if v == end:
            break
        for u in range(n):
            if matrix[v][u] == 1 and dist[u] == -1:
                dist[u] = dist[v] + 1
                parent[u] = v
                q.append(u)

    if dist[end] == -1:
        print(-1)
    elif start == end:
        print(0)
    else:
        print(dist[end])
        path = []
        curr = end
        while curr != -1:
            path.append(curr + 1)
            curr = parent[curr]
        path.reverse()
        print(*path)

if __name__ == '__main__':
    main()




def bfs(start, n, adj):
    visited = [False] * n 
    dist = [-1] * n 

    queue = deque([start])
    visited[start] = True
    dist[start] = 0

    while queue: 
        v = queue.popleft()
        for u in adj[v]:
            if not visited[u]:
                visited[u] = True 
                dist[u] = dist[v] + 1
                queue.append(u)
    return dist

def bfs(start, n, adj):
    visited = [False] * n
    dist = [-1] * n 

    queue = deque([start])
    visited[start] = True
    dist[start] = 0
    while queue:
        v = queue.popleft()
        for  u in adj[u]:
            if not visited[u]:
                visited[u] = True 
                dist[u] = dist[v] + 1
                queue.append(u)
    return dist 