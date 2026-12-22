import sys
import heapq

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    num_tests = int(input_data[0])
    idx = 1
    
    INF = 2009009999
    results = []
    
    for _ in range(num_tests):
        n = int(input_data[idx])
        m = int(input_data[idx+1])
        idx += 2
        
        adj = [[] for _ in range(n)]
        
        for _ in range(m):
            u = int(input_data[idx])
            v = int(input_data[idx+1])
            w = int(input_data[idx+2])
            idx += 3
            adj[u].append((v, w))
            adj[v].append((u, w))  # граф неориентированный
            
        start = int(input_data[idx])
        idx += 1
        
        dist = [INF] * n
        dist[start] = 0
        
        pq = [(0, start)]
        
        while pq:
            d, v = heapq.heappop(pq)
            
            if d > dist[v]:
                continue
                
            for u, w in adj[v]:
                nd = d + w
                if nd < dist[u]:
                    dist[u] = nd
                    heapq.heappush(pq, (nd, u))
                    
        results.append(" ".join(str(x) for x in dist))
        
    sys.stdout.write("\n".join(results))

if __name__ == "__main__":
    solve()