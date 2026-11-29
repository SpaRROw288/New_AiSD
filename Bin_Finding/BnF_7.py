def can_cut(ropes, k, d):
    count = 0
    for r in ropes:
        count += r // d
        if count >= k:
            return True
    return False


def max_length(ropes, k):
    left, right = 0, max(ropes)
    while left < right:
        mid = (left + right + 1) // 2   # +1 — ищем максимум
        if can_cut(ropes, k, mid):
            left = mid
        else:
            right = mid - 1
    return left


n, k = map(int, input().split())
ropes = [int(input()) for _ in range(n)]
print(max_length(ropes, k))