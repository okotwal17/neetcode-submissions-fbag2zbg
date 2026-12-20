# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxSum = float("-inf")
        def maxSum(node):
            if not node:
                return 0
            leftMax, rightMax = max(maxSum(node.left), 0), max(maxSum(node.right), 0)
            self.maxSum = max(node.val + leftMax + rightMax, self.maxSum)
            return max(node.val + leftMax, node.val + rightMax, node.val)
        maxSum(root)
        return self.maxSum
