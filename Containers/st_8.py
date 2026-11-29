from collections import deque

def main():
    n = int(input())
    
    # Левая половина (от начала до середины)
    left = deque()
    # Правая половина (от середины до конца)
    right = deque()
    
    for _ in range(n):
        line = input().split()
        cmd = line[0]
        
        if cmd == '+':
            num = int(line[1])
            right.append(num)
            
        elif cmd == '*':
            num = int(line[1])
            # Привилегированный встает сразу за центром, 
            # то есть в начало правой половины
            right.appendleft(num)
            
        elif cmd == '-':
            # Первый гоблин всегда находится в начале левой половины
            print(left.popleft())
            
        # Балансировка: левая часть должна быть либо равна правой, 
        # либо на 1 больше (чтобы "центр" всегда был четко определен)
        if len(right) > len(left):
            left.append(right.popleft())
        elif len(left) > len(right) + 1:
            right.appendleft(left.pop())

main()