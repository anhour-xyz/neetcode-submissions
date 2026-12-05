# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pos = {val: i for i, val in enumerate(inorder)}
        idx = 0

        def dfs(left,right):
            nonlocal idx
            if left > right:
                return
            root = TreeNode(preorder[idx])
            idx += 1
            mid = pos[root.val]
            root.left = dfs(left,mid-1)
            root.right = dfs(mid+1,right)
            return root

        return dfs(0,len(preorder)-1)
