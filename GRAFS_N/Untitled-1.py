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
    return 