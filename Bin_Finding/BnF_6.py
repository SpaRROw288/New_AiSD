def can_copy(n, x, y, t):
    # один экземпляр уже есть, за время t успеваем напечатать ещё:
    if t < min(x, y):
        return False
    t -= min(x, y)           # тратим время на первую копию (самый быстрый ксерокс)
    return 1 + t // x + t // y >= n


def min_time(n, x, y):
    left, right = 0, max(x, y) * n
    while left < right:
        mid = (left + right) // 2
        if can_copy(n, x, y, mid):
            right = mid
        else:
            left = mid + 1
    return left


n, x, y = map(int, input().split())
print(min_time(n, x, y))