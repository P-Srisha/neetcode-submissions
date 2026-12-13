# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            return 0

        result = None
        count = 0

        def dfs(node):
            nonlocal result, count
            if not node or result is not None:
                return
            dfs(node.left)
            count += 1
            if count == k:
                result = node.val
                return
            dfs(node.right)
        
        dfs(root)
        return result