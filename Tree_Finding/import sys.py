import sys 

class Node:
    def __init__(self, data):
        self.data = data 
        self.left = None 
        self.right = None 

class BST:
    def __init__(self):
        self.root = None 

    def BFS(node, level = 0, result = None):
        if result  is None:
            result = []
        if node is None:
            return result 
        if len(result) == level:
            result.append([])
        result[level].append(node.data)
        BFS(node.left, level + 1, result)
        BFS(node.right, level + 1, result)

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