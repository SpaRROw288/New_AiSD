def c_sort_all(arr):
    mn, mx = min(arr), max(arr)
    lower, offset = mn, 0
    if lower < 0:
        offset = abs(mn)
        arr = [el + offset for el in arr]
        mn, mx = min(arr), max(arr)    

    counter  = [0] * (mx+1)
    for el in arr:
        counter[el] += 1
    arr[:] = []

    for num in range(mx+1):
        arr += [num] * counter[num]
    if lower < 0:
        arr = [el - offset for el in arr]

    return arr


print(*(c_sort_all(list(map(int, input().split())))))