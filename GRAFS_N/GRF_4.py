import sys

sys.setrecursionlimit(100000)

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    s = int(input_data[1])
    
    matrix = []
    idx = 2
    for _ in range(n):
        row = [int(x) for x in input_data[idx:idx+n]]
        matrix.append(row)
        idx += n

    visited = [False] * n
    
    def dfs(v):
        visited[v] = True
        for u in range(n):
            if matrix[v][u] == 1 and not visited[u]:
                dfs(u)

    dfs(s - 1)
    
    print(sum(visited))

if __name__ == '__main__':
    main()
