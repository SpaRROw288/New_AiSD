import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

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
                break

    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))
    
def main():
    numbers = sys.stdin.read().split()
    
    bst = BST()
    for num_str in numbers:
        num = int(num_str)
        if num == 0:
            break  
        
        bst.insert(num)
        
    print(bst.height())

if __name__ == "__main__":
    main()