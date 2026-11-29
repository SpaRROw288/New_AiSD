import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    matrix = []
    idx = 1
    for _ in range(n):
        row = [int(x) for x in input_data[idx:idx+n]]
        matrix.append(row)
        idx += n

    sources = []
    sinks = []

    for i in range(n):
        if all(matrix[j][i] == 0 for j in range(n)):
            sources.append(i + 1)

        if all(matrix[i][j] == 0 for j in range(n)):
            sinks.append(i + 1)

    print(len(sources), *sources)
    print(len(sinks), *sinks)

if __name__ == '__main__':
    main()