class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BSTSet:
    def __init__(self):
        self.root = None
        self._size = 0

    def add(self, val):
        self.root, added = self._add(self.root, val)
        if added:
            self._size += 1

    def _add(self, node, val):
        if node is None:
            return TreeNode(val), True
        if val < node.val:
            node.left, added = self._add(node.left, val)
            return node, added
        if val > node.val:
            node.right, added = self._add(node.right, val)
            return node, added
        return node, False

    def __contains__(self, val):
        return self._contains(self.root, val)

    def _contains(self, node, val):
        if node is None:
            return False
        if val < node.val:
            return self._contains(node.left, val)
        if val > node.val:
            return self._contains(node.right, val)
        return True

    def __iter__(self):
        yield from self._inorder(self.root)

    def _inorder(self, node):
        if node is not None:
            yield from self._inorder(node.left)
            yield node.val
            yield from self._inorder(node.right)

    def __len__(self):
        return self._size

#test
s = BSTSet()   # AI 生成

for v in [50, 30, 70, 20, 40]:
    s.add(v)

print(30 in s)     # True
print(99 in s)     # False
print(list(s))     # [20, 30, 40, 50, 70]
print(len(s))      # 5

s.add(30)          # 重复
print(len(s))      # 应该还是 5