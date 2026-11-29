from collections import deque 

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        # Если нужна задача 765 (частоты), раскомментируй строку ниже:
        # self.count = 1 

class BST:
    def __init__(self):
        self.root = None

    # --- 1. ВСТАВКА ---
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
                # Если нужно считать частоты (задача 765):
                # node.count += 1
                break # Дубликаты игнорируем (стандартное поведение)

    # --- 2. ПОИСК ---
    def search(self, key):
        node = self.root
        while node is not None:
            if key == node.data:
                return True
            elif key < node.data:
                node = node.left
            else:
                node = node.right
        return False

    # --- 3. УДАЛЕНИЕ ---
    def delete(self, key):
        self.root, deleted = self._delete(self.root, key)
        return deleted

    def _delete(self, node, key):
        if node is None:
            return None, False

        if key < node.data:
            node.left, deleted = self._delete(node.left, key)
            return node, deleted
        elif key > node.data:
            node.right, deleted = self._delete(node.right, key)
            return node, deleted
        else:
            if node.left is None:
                return node.right, True 
            elif node.right is None:
                return node.left, True 
            else:
                max_node = self.find_max_node(node.left)
                node.data = max_node.data
                node.left, _ = self._delete(node.left, max_node.data)
                return node, True 

    # --- 4. МАКСИМУМ И МИНИМУМ ---
    def find_max_node(self, node):
        while node.right is not None:
            node = node.right
        return node

    def find_min_node(self, node):
        while node.left is not None:
            node = node.left
        return node

    def find_max(self):
        if self.root is None:
            return None
        return self.find_max_node(self.root).data

    def find_min(self):
        if self.root is None:
            return None
        return self.find_min_node(self.root).data

    # --- 5. ВЫСОТА И РАЗМЕР ---
    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))

    def size(self):
        return self._size(self.root)

    def _size(self, node):
        if node is None:
            return 0
        return 1 + self._size(node.left) + self._size(node.right)

    # --- 6. ПРОВЕРКА НА СБАЛАНСИРОВАННОСТЬ ---
    def is_balanced(self):
        return self._check_balance(self.root) != -1

    def _check_balance(self, node):
        if node is None:
            return 0
        left_h = self._check_balance(node.left)
        if left_h == -1: return -1
        right_h = self._check_balance(node.right)
        if right_h == -1: return -1
        if abs(left_h - right_h) > 1: return -1
        return 1 + max(left_h, right_h)


    # ==========================================
    # СЮДА ВСТАВЛЯЙ МЕТОДЫ ОБХОДОВ (DFS, BFS)
    # ==========================================
    
    def preoder(self):
        self._preoder(self.root)

    def _preoder(self, node):
        if node is None:
            return 
        print(node.data)
        self._preoder(node.left)
        self._preoder(node.right)
    def inoder(self):
        self._inoder(self.root)

    def _inoder(self, node):
        if node is None: return 
        self._inoder(node.left)
        self._inoder(node.right)
        print(node.data)
    

    def predoder(self):
        self._predoder(self.root)
    def _predoder(self, node):
        print(node.data)
        self._predoder(node)

    def height2(self):
        self._height_2(self.root)

    def _height2(self, node):
        if node is None: return 0 
        return 1 + max(self.height2(node.left), self.height2(node.right))

def find_second_max(self):
    if self.root is None or (self.root.left is None and self.root.right is None):
        return None 
    node = self.root
    parent = None

    while node.right is not None:
        parent = node
        node = node.right

    if node.left is not None:
        temp = node.left
        while temp is not None:
            temp = temp.right
        return temp.data
    return parent.data

def BFS(self):
    if self.root is None: return None 
    q = deque([self.root])
    while q:
        node = q.popleft()
        print(node.data)
        if node.left: q.append(node.left)
        if node.right: q.append(node.right)

def height_3(self):
    pass
def _height3(self, node):
    if node is None: return 0
    return 1 + max(self.height3(node.left), self.height3(node.right))
