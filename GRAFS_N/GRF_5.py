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