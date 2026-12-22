def bfs(start, n, adj):
    queue = deque([start])
    dist = [-1] * n
    dist[start] = 0

    while queue:
        v = queue.popleft()
        for u in adj[v]:
            if dist[u] == -1:
                dist[u] = dist[v] + 1
                queue.append(u)

def dfs(start, n, adj):
    visited = [False] * n 
    visited[start] = True 
    stack = [start]
    order = []

    while stack:
        v = stack.pop()
        order.append(v)
        for u in adj[v]:
            if not visited[u]:
                visited[u] = True 
                stack.append(u)

    return 




def bfs(start, n, adj):
    queu = deque([start])
    