import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    idx = 1
    matrix = []
    for _ in range(n):
        row = [int(x) for x in input_data[idx:idx+n]]
        matrix.append(row)
        idx += n

    for i in range(n):
        if matrix[i][i] != 0:
            print("NO")
            return
            
    for i in range(n):
        for j in range(n):
            if matrix[i][j] != matrix[j][i]:
                print("NO")
                return
                
    print("YES")

if __name__ == '__main__':
    main()

