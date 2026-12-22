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

    def dfs(v):
        visited[v] = True
        for u in adj[v]:
            if not visited[u]:
                dfs(u)

    dfs(1)
     
    if all(visited[1:]) and m == n - 1:
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    main()


import sys
#Дерево — это связный граф без циклов.
def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    m = int(input_data[1])
    
    if m == n - 1:
        print("YES")
    else:
        print("NO")

if __name__ == "__main__":
    solve()    