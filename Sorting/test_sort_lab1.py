from functools import cmp_to_key
data = [
  ["Анна", "Петрова", 45000, 15000],
  ["Борис", "Иванов", 50000, 50000],       #совпадают
  ["Виктория", "Смирнова", 52000, 18000],
  ["Глеб", "Кузнецов", 75000, 75000],   
  ["Дарья", "Васильева", 48000, 12000],
  ["Евгений", "Попов", 82000, 25000],
  ["Жанна", "Соколова", 55000, 55000],   
  ["Игорь", "Михайлов", 68000, 17000],
  ["Андрей", "Новиков", 50000, 50000],    # совпадают
  ["Лев", "Федоров", 90000, 40000]
]




def arr_sort(arr_a,arr_b):
    arr_sum_a = arr_a[2] + arr_a[3]
    arr_sum_b = arr_b[2] + arr_b[3]
    if  arr_sum_a != arr_sum_b:
        if arr_sum_a > arr_sum_b:
            return -1
        else:
            return 1
    if arr_a[0] > arr_b[0]:
        return 1
    return -1



s_data = data.sort(key=cmp_to_key(arr_sort))
for item in data:
    print(*item)



    # for item in arr:
    #     item_all_money = item[2]+item[3]
    #     item += [item_all_money]
    # s_data = data.sort(key=lambda arr: arr[4], reverse=True)

    # for i in range(len(s_data)):
    #     if arr[i][4] == arr[i + 1][4]:



# s_data = sorted(data, key=lambda arr: arr[2]+arr[3], reverse=True)
# for item in s_data:
#     print(item)
#     print('\n')

# print(s_data, sep='\n')
#points.sort(key=lambda p: p.dist_sq())
