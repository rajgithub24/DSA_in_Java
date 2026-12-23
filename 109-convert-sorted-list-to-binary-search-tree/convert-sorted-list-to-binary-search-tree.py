# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        if head is None:
            return None
        def convertToBFS(start, end):
            if start == end:
                return None
            slow, fast = start, start
            while fast != end and fast.next != end:
                slow = slow.next
                fast = fast.next.next
            root = TreeNode(slow.val)
            root.left = convertToBFS(start, slow)
            root.right = convertToBFS(slow.next, end)
            return root
        return convertToBFS(head, None)