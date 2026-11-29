def bin_search(arr, target):
    left, right = 0, len(arr) - 1

    while left < right:
        md = (left + right) // 2
        if arr[md] < target:
            left = md + 1
        else:
            right = md

    condidates = [arr[left]]

    if left > 0:
        condidates.append(arr[left - 1])

    best_choice = condidates[0]
    for el in condidates:
        if abs(el - target) < abs(best_choice - target) or \
        (abs(el - target) == abs(best_choice - target) and el < best_choice):
            best_choice = el

    return best_choice


n,k = map(int, input().split())
a = list(map(int, input().split()))
qr = list(map(int, input().split()))

for el in qr:
    print(bin_search(a, el))