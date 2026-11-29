import sys
import random

sys.setrecursionlimit(300000)

class Node:
    __slots__ = ('key', 'priority', 'left', 'right')
    def __init__(self, key):
        self.key = key
        self.priority = random.random()
        self.left = None
        self.right = None

def split(node, key):
    if node is None:
        return None, None
    if node.key < key:
        a, b = split(node.right, key)
        node.right = a
        return node, b
    else:
        a, b = split(node.left, key)
        node.left = b
        return a, node

def merge(left, right):
    if left is None: return right
    if right is None: return left
    if left.priority > right.priority:
        left.right = merge(left.right, right)
        return left
    else:
        right.left = merge(left, right.left)
        return right

def insert(node, key):
    if find(node, key):  # Если элемент уже есть, ничего не делаем
        return node
    left, right = split(node, key)
    return merge(merge(left, Node(key)), right)

def find(node, key):
    while node:
        if node.key == key:
            return True
        elif key < node.key:
            node = node.left
        else:
            node = node.right
    return False

def lower_bound(node, key):
    res = -1
    while node:
        if node.key >= key:
            res = node.key
            node = node.left
        else:
            node = node.right
    return res

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    root = None
    
    idx = 1
    for _ in range(n):
        op = input_data[idx]
        val = int(input_data[idx+1])
        idx += 2
        
        if op == '+':
            root = insert(root, val)
        else:
            ans = lower_bound(root, val)
            print(ans)
            if ans != -1:
                # Обновляем root, так как в условии сказано, что нужно добавить (i + y)
                # Но если ans != -1, y = ans. Добавляем (val + ans) % 10^9
                new_val = (val + ans) % 1000000000
                root = insert(root, new_val)

if __name__ == '__main__':
    main()