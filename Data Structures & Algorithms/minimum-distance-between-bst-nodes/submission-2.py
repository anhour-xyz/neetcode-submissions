# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        self.res = float('inf')
        pre = float('-inf')
        def dfs(root):
            if not root: return
            dfs(root.left)
            nonlocal pre
            self.res = min(self.res, root.val - pre)
            pre = root.val
            dfs(root.right)
        dfs(root)
        return self.res