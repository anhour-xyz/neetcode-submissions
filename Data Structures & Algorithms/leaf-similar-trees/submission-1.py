# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def find(self,root):
        self.res = []
        def dfs(root):
            if not root: return 
            if not root.left and not root.right:
                self.res.append(root.val)
            dfs(root.left)
            dfs(root.right)
        dfs(root)
        return self.res


    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        return self.find(root1) == self.find(root2)