def quick_sort(arr, lo = 0, hi = None):
    if hi == None:
        hi = len(arr) - 1
    if lo >= hi:
        return arr
    p = part(arr, lo, hi)
    quick_sort(arr, lo, p-1)
    quick_sort(arr, p+1, hi)
    return arr


def part(arr, lo, hi):
    pivot = arr[hi]
    i = lo - 1
    for j in range(lo, hi):
        if arr[j] <= pivot:
            i+=1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[hi] = arr[hi], arr[i+1]
    return i+1

n = int(input())
print(*quick_sort((list(map(int, input().split())))))