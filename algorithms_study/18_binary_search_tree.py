"""18_binary_search_tree.py

Arvore Binaria de Busca:
- valores menores ficam na esquerda
- valores maiores ficam na direita
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)

    return root


def search(root, value):
    if root is None:
        return False

    if value == root.value:
        return True

    if value < root.value:
        return search(root.left, value)

    return search(root.right, value)


def print_in_order(root):
    if root is None:
        return

    print_in_order(root.left)
    print(root.value)
    print_in_order(root.right)


if __name__ == "__main__":
    root = None

    for numero in [5, 3, 7, 2, 4, 6, 8]:
        root = insert(root, numero)

    print("Valores em ordem:")
    print_in_order(root)

    print("Buscar 4:", search(root, 4))
    print("Buscar 10:", search(root, 10))

