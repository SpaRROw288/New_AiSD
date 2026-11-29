import sys

def main():
    sys.setrecursionlimit(100000)
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    matrix = []
    idx = 1
    for _ in range(n):
        row = [int(x) for x in input_data[idx:idx+n]]
        matrix.append(row)
        idx += n

    color = [0] * n  
    has_cycle = False

    def dfs(v):
        nonlocal has_cycle
        color[v] = 1
        for u in range(n):
            if matrix[v][u] == 1:
                if color[u] == 0:
                    dfs(u)
                elif color[u] == 1:
                    has_cycle = True
        color[v] = 2

    for i in range(n):
        if color[i] == 0 and not has_cycle:
            dfs(i)

    print(1 if has_cycle else 0)

if __name__ == '__main__':
    main()