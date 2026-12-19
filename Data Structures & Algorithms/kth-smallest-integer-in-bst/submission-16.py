# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.i = 0
        self.result = [-1]
        def kthSmall(node):
            if not node:
                return
            kthSmall(node.left)
            self.i += 1
            if self.i == k:
                self.result[0] = node.val
            kthSmall(node.right)
            return
        kthSmall(root)
        return self.result[0]