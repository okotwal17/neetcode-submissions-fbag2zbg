# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def good(node, maxVal):
            if not node:
                return 0
            maxVal = max(maxVal, node.val)
            isGood = 1 if node.val >= maxVal else 0
            return isGood + good(node.left, maxVal) + good(node.right, maxVal)
        return good(root, float("-inf"))