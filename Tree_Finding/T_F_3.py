import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.size = 1  

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return
        
        node = self.root
        while True:
            if key < node.data:
                node.size += 1 
                if node.left is None:
                    node.left = Node(key)
                    break
                node = node.left
            elif key > node.data:
                node.size += 1
                if node.right is None:
                    node.right = Node(key)
                    break
                node = node.right
            else:
                break

    def count_elements(self):
        if self.root is None:
            return 0
        return self.root.size  # Ответ всегда лежит в корне!


def main():
    numbers = sys.stdin.read().split()
    
    bst = BST()
    for num_str in numbers:
        num = int(num_str)
        if num == 0:
            break
        bst.insert(num)
        
    print(bst.count_elements())

if __name__ == "__main__":
    main()