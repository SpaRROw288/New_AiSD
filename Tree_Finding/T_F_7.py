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
                break  # Дубликаты игнорируем

    # Вывод узлов с двумя детьми в порядке возрастания
    def print_forks(self):
        self._print_forks(self.root)

    def _print_forks(self, node):
        if node is None:
            return
        

        self._print_forks(node.left)


        if node.left is not None and node.right is not None:
            print(node.data)
            
        # Идем вправо
        self._print_forks(node.right)

def main():
    numbers = sys.stdin.read().split()
    
    bst = BST()
    for num_str in numbers:
        num = int(num_str)
        if num == 0:
            break
        bst.insert(num)
        
    bst.print_forks()

if __name__ == "__main__":
    main()