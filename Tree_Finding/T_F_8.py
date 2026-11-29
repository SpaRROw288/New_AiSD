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

    def print_branches(self):
        self._print_branches(self.root)

    def _print_branches(self, node):
        if node is None:
            return
        
        self._print_branches(node.left)
        

        if (node.left is None) != (node.right is None):
            print(node.data)
            
        self._print_branches(node.right)

def main():
    numbers = sys.stdin.read().split()
    
    bst = BST()
    for num_str in numbers:
        num = int(num_str)
        if num == 0:
            break
        bst.insert(num)
        
    bst.print_branches()

if __name__ == "__main__":
    main()