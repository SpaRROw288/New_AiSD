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

    def is_balanced(self):
        return self._check_balance(self.root) != -1

    def _check_balance(self, node):
        if node is None:
            return 0 
        

        left_height = self._check_balance(node.left)
        if left_height == -1:
            return -1  
            

        right_height = self._check_balance(node.right)
        if right_height == -1:
            return -1 
            

        if abs(left_height - right_height) > 1:
            return -1  
            

        return 1 + max(left_height, right_height)

def main():
    numbers = sys.stdin.read().split()
    
    bst = BST()
    for num_str in numbers:
        num = int(num_str)
        if num == 0:
            break  # Конец ввода
        bst.insert(num)
        
    if bst.is_balanced():
        print("YES")
    else:
        print("NO")

if __name__ == "__main__":
    main()