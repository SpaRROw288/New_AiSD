import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.count = 1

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
                if node.left is None:
                    node.left = Node(key)
                    break
                node = node.left
            elif key > node.data:
                if node.right is None:
                    node.right = Node(key)
                    break
                node = node.right
            else:
                node.count += 1
                break

    def print_in_order(self):
        self._in_order(self.root)

    def _in_order(self, node):
        if node is None:
            return
        self._in_order(node.left)
        print(f"{node.data} {node.count}")
        self._in_order(node.right)

def main():
    numbers = sys.stdin.read().split()
    
    bst = BST()
    for num_str in numbers:
        num = int(num_str)
        if num == 0:
            break
        bst.insert(num)
        
    bst.print_in_order()

if __name__ == "__main__":
    main()