"""
Given a binary tree, determine if it is a valid binary search tree (BST).

Changed "and" to "or" condition in line 12, removed if early return condition

pr: https://github.com/keon/algorithms/pull/474
"""
def is_bst(root):
    stack = []
    pre = None

    while root or stack:
        while root:
            stack.append(root)
            root = root.left
        root = stack.pop()
        if pre and root.val <= pre.val:
            return False
        pre = root
        root = root.right

    return True
