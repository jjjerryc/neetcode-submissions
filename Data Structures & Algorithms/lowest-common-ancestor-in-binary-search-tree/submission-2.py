# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        if not root:
            return None

        large = max(p.val, q.val)
        small = min(p.val, q.val)

        if root == p or root == q:
            return root
        elif small < root.val < large:
            return root
        elif root.val < small:
            return self.lowestCommonAncestor(root.right, p, q)
        elif root.val > large:
            return self.lowestCommonAncestor(root.left, p, q)
        