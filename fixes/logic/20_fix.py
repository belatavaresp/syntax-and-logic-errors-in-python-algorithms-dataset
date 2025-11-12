"""
Inorder traversal of a binary tree implementation

Replaced and with or in line 14 and add to append in line 19

pr: https://github.com/keon/algorithms/pull/11
"""

def inorder(root):
    res = []
    if not root:
        return res
    stack = []
    while root or stack:
        while root:
            stack.append(root)
            root = root.left
        root = stack.pop()
        res.append(root.val)
        root = root.right
    return res
