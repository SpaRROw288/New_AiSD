def dijkstra(graph, start, end):
    n = len(graph)
    visited = [False] * n 
    dist = [float('inf')] * n 
    dist[start] = 0

    for _ in range(n):
        min_dist = float('inf')
        min_ind = -1
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                min_ind = i
            if min_ind == -1:
                break

            visited[min_ind] = True 
            for i in range(n):
                if graph[min_ind][i] >= 0:
                    new_dist = dist[min_ind] + graph[min_ind][i]
                    if new_dist < dist[i]:
                        dist[i] = new_dist
    return dist[end] if dist[end] != float('inf') else -1 



def deikstra(start, graph, end):
    n = len(graph)
    visited = [False] * n 
    dist = [float('inf')] * n 
    dist[start] = 0

    for _ in range(n):
        min_dist = float('inf')
        min_ind = -1
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                min_ind = i

            if min_ind == -1:
                break
            visited[min_ind] = True
            for i in range(n):
                if graph[min_ind][i] >= 0:
                    new_dist = dist[min_dist] + graph[min_ind][i]
                    if new_dist < dist[i]:
                        dist[i] = new_dist
    return dist[end] if dist[end] != -1 else -1 



def deijk(start, graph, end):
    n = len(graph)
    visited = [False] * n 
    dist = [float('inf')] * n 
    dist[start] = 0

    for _ in range(n):
        min_dist = float('inf')
        min_ind = -1
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                min_ind = i
            if min_ind == -1:
                break
            visited[min_ind] = True 
            for i in range(n):
                if graph[min_ind][i] >= 0:
                    new_dist = dist[min_ind] + graph[min_ind][i]
                    if new_dist < min_dist[i]:
                        min_dist[i] = new_dist
    return dist[end] if dist[end] != -1 else -1 


def deiks(graph, start, end):
    n = len(graph)
    dist = [float('inf')]  * n
    visited = [False] * n 
    dist[start] = 0 
    for _ in range(n):
        min_dist = float('inf')
        min_ind = -1 
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                min_ind = i
            if min_ind == -1:
                break
            visited[min_ind] = True 
            for i in range(n):
                if graph[min_ind][i] >= 0:
                    new_dist = dist[min_ind] + graph[min_ind][i]
                    if new_dist < min_dist[i]:
                        min_dist[i] = new_dist
    return dist[end] if dist[end] != -1 else -1


 #КУЧААААА 



import heapq

def deijkstra(grahp, start, end):
    dist = {node: float('inf') for node in grahp}
    dist[start] = 0
    pq = [(0, start)]
    heapq.heapify(pq)
    while pq:
        cur_dist, cur_ver = heapq.heappop(pq)
        if cur_ver == end:
            return dist[end]
        if dist[cur_ver] < cur_dist:
            continue
        for neighbor, weight in grahp[cur_ver].items():
            d = cur_dist + weight
            if d < dist[neighbor]:
                dist[neighbor] = d
                heapq.heappush(pq, (d, neighbor))

    return -1 



def deiks(graph, start, end):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    pq = [(0, start)]
    heapq.heapify(pq)

    while pq:
        cur_dist, cur_ver = heapq.heappop(pq)

        if cur_ver == end:
            return[end]
        if dist[cur_ver] < cur_dist:
            continue 

        for neighbor, weight in graph[cur_ver].items():
            d = cur_dist + weight
            if d < dist[neighbor]:
                dist[neighbor] = d
                heapq.heappush(pq, (d, neighbor))

    return -1 



def f(graph, start, end):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0

    pq = [(0, start)]
    heapq.heapify(pq)

    while pq:
        cur_dist, cur_ver = heapq.heappop(pq)
        if cur_ver == end:
            return dist[end]
        if dist[cur_ver] < cur_dist:
            continue
        for neighbor, weight  in graph[cur_ver].items():
            d = dist[cur_ver] + weight
            if d < dist[neighbor]:
                dist[neighbor] = d
                heapq.heappush(pq, (d, neighbor))


def d(graph, start, end):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0

    pq = [(0, start)]
    heapq.heapify(pq)

    while pq:
        cur_dist, cur_ver = heapq.heappop(pq)

        if cur_ver == end:
            return dist[end]
        if dist[cur_ver] < cur_dist:
            continue
        for neighbor, weight in graph[cur_ver].items():
            d = dist[cur_ver] + weight
            if d < dist[neighbor]:
                dist[neighbor] = d
                heapq.heappush(pq, (d, neighbor))

    return -1 
