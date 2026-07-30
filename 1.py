import random
import time


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)
        return node

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return node
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            min_node = self._find_min(node.right)
            node.key = min_node.key
            node.right = self._delete(node.right, min_node.key)
            return node

    def _find_min(self, node):
        while node.left:
            node = node.left
        return node

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None or node.key == key:
            return node is not None
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def get_depths(self):
        depths = []
        self._get_depths(self.root, 0, depths)
        return depths

    def _get_depths(self, node, depth, depths):
        if node is None:
            return
        depths.append(depth)
        self._get_depths(node.left, depth + 1, depths)
        self._get_depths(node.right, depth + 1, depths)

    def print_tree(self):
        if self.root is None:
            print("Tree is empty")
            return
        self._print_tree(self.root, "", True)

    def _print_tree(self, node, prefix, is_last):
        if node is not None:
            print(prefix + ("└── " if is_last else "├── ") + str(node.key))
            new_prefix = prefix + ("    " if is_last else "│   ")
            children = []
            if node.left:
                children.append(('L', node.left))
            if node.right:
                children.append(('R', node.right))
            for i, (label, child) in enumerate(children):
                is_last_child = (i == len(children) - 1)
                print(new_prefix + ("└── " if is_last_child else "├── ") + f"[{label}] {child.key}")
                self._print_tree(child, new_prefix + ("    " if is_last_child else "│   "), True)


class AVLTree:
    def __init__(self):
        self.root = None

    def _height(self, node):
        return node.height if node else 0

    def _balance_factor(self, node):
        return self._height(node.left) - self._height(node.right)

    def update_height(self, node):
        if node:
            node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _right_rotate(self, y):
        x = y.left
        t2 = x.right
        x.right = y
        y.left = t2
        self.update_height(y)
        self.update_height(x)
        return x

    def _left_rotate(self, x):
        y = x.right
        t2 = y.left
        y.left = x
        x.right = t2
        self.update_height(x)
        self.update_height(y)
        return y

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)

        self.update_height(node)
        balance = self._balance_factor(node)
        if balance > 1 and key < node.left.key:
            return self._right_rotate(node)
        if balance < -1 and key > node.right.key:
            return self._left_rotate(node)
        if balance > 1 and key > node.left.key:
            node.left = self._left_rotate(node.left)
            return self._right_rotate(node)
        if balance < -1 and key < node.right.key:
            node.right = self._right_rotate(node.right)
            return self._left_rotate(node)
        return node

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return node
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            min_node = self._find_min(node.right)
            node.key = min_node.key
            node.right = self._delete(node.right, min_node.key)
        if node is None:
            return node

        self.update_height(node)
        balance = self._balance_factor(node)
        if balance > 1 and self._balance_factor(node.left) >= 0:
            return self._right_rotate(node)
        if balance > 1 and self._balance_factor(node.left) < 0:
            node.left = self._left_rotate(node.left)
            return self._right_rotate(node)
        if balance < -1 and self._balance_factor(node.right) <= 0:
            return self._left_rotate(node)
        if balance < -1 and self._balance_factor(node.right) > 0:
            node.right = self._right_rotate(node.right)
            return self._left_rotate(node)
        return node

    def _find_min(self, node):
        while node.left:
            node = node.left
        return node

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None or node.key == key:
            return node is not None
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def get_depths(self):
        depths = []
        self._get_depths(self.root, 0, depths)
        return depths

    def _get_depths(self, node, depth, depths):
        if node is None:
            return
        depths.append(depth)
        self._get_depths(node.left, depth + 1, depths)
        self._get_depths(node.right, depth + 1, depths)

    def print_tree(self):
        if self.root is None:
            print("Tree is empty")
            return
        self._print_tree(self.root, "", True)

    def _print_tree(self, node, prefix, is_last):
        if node is not None:
            print(prefix + ("└── " if is_last else "├── ") + str(node.key))
            new_prefix = prefix + ("    " if is_last else "│   ")
            children = []
            if node.left:
                children.append(('L', node.left))
            if node.right:
                children.append(('R', node.right))
            for i, (label, child) in enumerate(children):
                is_last_child = (i == len(children) - 1)
                print(new_prefix + ("└── " if is_last_child else "├── ") + f"[{label}] {child.key}")
                self._print_tree(child, new_prefix + ("    " if is_last_child else "│   "), True)


def measure_tree(data, name):
    res = {}
    bst = BST()
    try:
        start = time.perf_counter()
        for x in data:
            bst.insert(x)
        bst_build_time = time.perf_counter() - start
        bst_depths = bst.get_depths()
        bst_avg_depth = sum(bst_depths) / len(bst_depths) if bst_depths else 0
        bst_max_depth = max(bst_depths) if bst_depths else 0
    except RecursionError:
        bst_build_time = float('inf')
        bst_avg_depth = float('inf')
        bst_max_depth = float('inf')
    avl = AVLTree()
    start = time.perf_counter()
    for x in data:
        avl.insert(x)
    avl_build_time = time.perf_counter() - start
    avl_depths = avl.get_depths()
    avl_avg_depth = sum(avl_depths) / len(avl_depths) if avl_depths else 0
    avl_max_depth = max(avl_depths) if avl_depths else 0

    res['name'] = name
    res['bst_time'] = bst_build_time
    res['bst_avg'] = bst_avg_depth
    res['bst_max'] = bst_max_depth
    res['avl_time'] = avl_build_time
    res['avl_avg'] = avl_avg_depth
    res['avl_max'] = avl_max_depth
    return res, bst, avl


def main():
    random.seed(42)
    data_random = [random.randint(0, 10000) for _ in range(1000)]
    data_sorted = list(range(1000))

    data_pattern = [1]
    for i in range(2, 1000, 2):
        data_pattern.append(i + 1)
        data_pattern.append(i)
    data_pattern = data_pattern[:1000]

    res1, bst1, avl1 = measure_tree(data_random, 'Random')
    res2, bst2, avl2 = measure_tree(data_sorted, 'Sorted')
    res3, bst3, avl3 = measure_tree(data_pattern, 'Pattern')

    print("Сравнение BST и AVL-дерева")
    print()
    print(
        f"{'Набор данных':<25} | {'Дерево':<6} | {'Время постр. (с)':<18} | {'Средняя глубина':<16} | {'Макс. глубина':<14}")
    for res in [res1, res2, res3]:
        print(
            f"{res['name']:<25} | {'BST':<6} | {res['bst_time']:<18.6f} | {res['bst_avg']:<16.2f} | {res['bst_max']:<14}")
        print(f"{'':<25} | {'AVL':<6} | {res['avl_time']:<18.6f} | {res['avl_avg']:<16.2f} | {res['avl_max']:<14}")
    print()
    print("Вставка [7, 5, 2, 6, 3, 4, 1, 8, 9, 0]")
    demo = AVLTree()
    for x in [7, 5, 2, 6, 3, 4, 1, 8, 9, 0]:
        demo.insert(x)
    demo.print_tree()

    print()
    print("Поиск 5:", "Найден" if demo.search(5) else "Не найден")
    print("Поиск 10:", "Найден" if demo.search(10) else "Не найден")

    print("\nПАТТЕРН")
    print(f"Всего элементов: {len(data_pattern)}")
    print("\nПример первых 10 элементов паттерна:")
    print(f"{data_pattern[:10]}")
    print()
    print("Удаление 3:")
    demo.delete(3)
    demo.print_tree()


if __name__ == "__main__":
    main()