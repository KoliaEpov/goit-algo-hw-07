class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root


def max(root):
    if root is None:
        return None
    
    if root.right is None:
        return root.val
    return max(root.right)


def min(root):
    if root is None:
        return None
    
    if root.left is None:
        return root.val
    return min(root.left)


def sum(root):
    left_sum = 0
    right_sum = 0

    if root.left:
        left_sum += sum(root.left)
    if root.right:
        left_sum += sum(root.right)
    
    return root.val + left_sum + right_sum


def main():
    root = Node(5)
    root = insert(root, 1)
    root = insert(root, 2)
    root = insert(root, 4)
    root = insert(root, 7)
    root = insert(root, 6)
    root = insert(root, 9)
    print('max', max(root))
    print('min', min(root))
    print('sum', sum(root))


if __name__ == "__main__":
    main()
