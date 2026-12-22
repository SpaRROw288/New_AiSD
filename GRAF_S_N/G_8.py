import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    n = int(input_data[0])
    
    # Считываем матрицу смежности
    reach = []
    idx = 1
    for _ in range(n):
        row = list(map(int, input_data[idx:idx+n]))
        reach.append(row)
        idx += n
        
    # Алгоритм Флойда-Уоршелла для транзитивного замыкания
    for k in range(n):
        for i in range(n):
            # Если из i можно добраться до k
            if reach[i][k] == 1:
                for j in range(n):
                    # И если из k можно добраться до j
                    if reach[k][j] == 1:
                        # То из i можно добраться до j
                        reach[i][j] = 1
                        
    # Выводим результат
    for row in reach:
        print(*(row))

if __name__ == "__main__":
    solve()