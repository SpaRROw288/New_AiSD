import sys
class Node:
    def __init__(self, data):
        self.data = data 
        self.left = None 
        self.right = None 

class BST:
    def __init__(self):
        self.root = None 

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

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return True
        node = self.root
        while True:
            if key == node.data:
                return False
            elif key < node.data:
                if node.left is None:
                    node.left = Node(key)
                    return True 
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(key)
                    return True 
                node = node.right

    def find_max(self, node):
        while node.right is not None:
            node = node.right
        return node

    def delete(self, key):
        self.root, deleted = self._delete(self.root, key)
        return deleted

    def _delete(self,node,  key):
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
                max_node = self.find_max(node.left)
                node.data = max_node.data
                node.left, _ = self._delete(node.left, max_node.data)
                return node, True 


    def print_BST(self):
        self._print_BST(self.root, 0)

    def _print_BST(self, node, level):
        if node is None:
            return 
        self._print_BST(node.left, level + 1)
        print("." * level + str(node.data))
        self._print_BST(node.right, level + 1)


def main():
    bst = BST()

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
            
        parts = line.split()
        command = parts[0]
        
        if command == "ADD":
            n = int(parts[1])
            if bst.insert(n):
                print("DONE")
            else:
                print("ALREADY")
                
        elif command == "DELETE":
            n = int(parts[1])
            if bst.delete(n):
                print("DONE")
            else:
                print("CANNOT")
                
        elif command == "SEARCH":
            n = int(parts[1])
            if bst.search(n):
                print("YES")
            else:
                print("NO")
                
        elif command == "PRINTTREE":
            bst.print_BST()

if __name__ == "__main__":
    main()