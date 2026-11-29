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

    def find_second_max(self):
        # Идем вправо до упора, запоминая родителя
        node = self.root
        parent = None
        
        while node.right is not None:
            parent = node
            node = node.right
            
        # Проверяем, есть ли у максимума левое поддерево
        if node.left is not None:
            # Если есть, второй максимум — это самый правый в левом поддереве
            temp = node.left
            while temp.right is not None:
                temp = temp.right
            return temp.data
        else:
            # Если левого нет, то второй максимум — это родитель
            return parent.data

def main():
    # Читаем все числа
    numbers = sys.stdin.read().split()
    
    bst = BST()
    for num_str in numbers:
        num = int(num_str)
        if num == 0:
            break  # Конец ввода
        bst.insert(num)
        
    print(bst.find_second_max())

if __name__ == "__main__":
    main()