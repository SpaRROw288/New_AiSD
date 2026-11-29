def can_fit(w, h, n, s):
    cols = s // w
    rows = s // h
    return cols * rows >= n


def min_board(w, h, n):
    left, right = 1, max(w, h) * n          
    while left < right:
        mid = (left + right) // 2
        if can_fit(w, h, n, mid):
            right = mid                    
        else:
            left = mid + 1
    return left


w, h, n = map(int, input().split())
print(min_board(w, h, n))