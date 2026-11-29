import math as m

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


    def dist_sq(self):
        return m.sqrt(self.x * self.x + self.y* self.y)

n = int(input())
points = []
for _ in range(n):
    x, y = map(int, input().split())
    points.append(Point(x,y))

points.sort(key=lambda p: p.dist_sq())

for p in points:
    print(p.x, p.y)