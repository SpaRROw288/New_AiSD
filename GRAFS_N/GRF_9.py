import sys
from collections import deque

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    x1 = int(input_data[1]) - 1
    y1 = int(input_data[2]) - 1
    x2 = int(input_data[3]) - 1
    y2 = int(input_data[4]) - 1

    moves = [
        (2, 1), (2, -1), (-2, 1), (-2, -1),
        (1, 2), (1, -2), (-1, 2), (-1, -2)
    ]

    q = deque([(x1, y1)])
    dist = [[-1] * n for _ in range(n)]
    parent = [[None] * n for _ in range(n)]
    dist[x1][y1] = 0

    while q:
        x, y = q.popleft()
        if x == x2 and y == y2:
            break
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n and dist[nx][ny] == -1:
                dist[nx][ny] = dist[x][y] + 1
                parent[nx][ny] = (x, y)
                q.append((nx, ny))

    print(dist[x2][y2])

    path = []
    curr = (x2, y2)
    while curr is not None:
        path.append((curr[0] + 1, curr[1] + 1))
        curr = parent[curr[0]][curr[1]]

    path.reverse()
    for x, y in path:
        print(x, y)

if __name__ == '__main__':
    main()