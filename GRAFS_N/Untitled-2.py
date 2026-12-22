def dfs(start, n, adj):
    visited = [False] * n
    stack = [start]
    order = []
    visited[start] = True
    while stack:
        v = stack.pop()
        order.append(v)
        for u in adj[v]:
            if visited[u] == False:
                visited[u] = True 
                stack.append(u)
    return visited, order 

def bfs(start, n, adj):
    dist = [-1] * n 
    q = deque([start])
    dist[start] = 0

    while q: 
        v = q.popleft()
        for u in adj(v):
            if dist[u] ==  -1:
                dist[u] = dist[v] + 1
                q.apppend(u)
    return 
ok = False

def graf_check(v, colors, adj, parent):
    global ok 
    colors[v] = 'Grey'

    for u in adj[v]:
        if colors[u] == 'Grey':
            if u != parent:
                graf_check(u,colors, adj, v)
        elif colors[u] == 'White':
            graf_check(v, colors, adj, parent)

    colors[v] = 'Black'