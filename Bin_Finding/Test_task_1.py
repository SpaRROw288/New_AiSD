def bin_search(arr, target):
    if target > arr[0]: return -1
    else: 
        left, right = 0, len(arr) - 1
        while left < right: 
            md = (left + right + 1) // 2
            if arr[md]  >= target:
                left = md
            else:
                right = md - 1
        return left 
    

data = [9, 8, 8, 6, 6, 6, 4, 3, 3, 2, 0]
data_test = [6, 9, 5, -3, 10, 7, 3]
for el in data_test:
    print(bin_search(data, el))


