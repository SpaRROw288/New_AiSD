import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])
    
    unique_edges = set()
    idx = 2
    
    for _ in range(m):
        u = int(input_data[idx])
        v = int(input_data[idx+1])
        idx += 2
        
        if u != v:
            edge = (min(u, v), max(u, v))
            unique_edges.add(edge)
            

    if len(unique_edges) == n * (n - 1) // 2:
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    main()