# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def height(self, node):
        if node is None:
            return 0
        LH = self.height(node.left)
        if LH == -1:
            return -1
        RH = self.height(node.right)
        if RH == -1:
            return -1
        if abs(LH - RH) > 1:
            return -1
        return 1 + max(LH, RH)
    def isBalanced(self, root: TreeNode | None) -> bool:
        x = self.height(root)
        if x == -1:
            return False
        return True