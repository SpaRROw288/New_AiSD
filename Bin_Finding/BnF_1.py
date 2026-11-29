def bin_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        md = (left + right) // 2
        if arr[md] == target:
            return True 
        elif arr[md] < target:
            left = md + 1
        else:
            right = md - 1
    return False 

n, k = map(int, input().split())
sort_arr = list(map(int, input().split()))
a = list(map(int, input().split()))

for el in a:
    print("YES" if bin_search(sort_arr, el) else "NO")