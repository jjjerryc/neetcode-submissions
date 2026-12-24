# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        if not root:
            return True

        stack = []

        def inorder_dfs(node):
            nonlocal stack

            if not node:
                return

            inorder_dfs(node.left)
            stack.append(node.val)
            inorder_dfs(node.right)

        inorder_dfs(root)

        for i in range(1, len(stack)):
            if stack[i] <= stack[i-1]:
                return False

        return True
            