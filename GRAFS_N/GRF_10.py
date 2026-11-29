import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])
    
    idx = 2
    edges = []
    for _ in range(m):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        edges.append((u, v))
        idx += 2
        
    perm = [int(x) for x in input_data[idx:idx+n]]
    
    pos = [0] * (n + 1)
    for i in range(n):
        pos[perm[i]] = i
        
    for u, v in edges:
        if pos[u] >= pos[v]:
            print("NO")
            return
            
    print("YES")

if __name__ == '__main__':
    main()