# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = prev = ListNode(0)
        prev.next = head
        curr = head
        count = 0
        while curr:
            curr = curr.next
            count+=1
        while count >= k:
            curr = prev.next
            temp = curr.next
            i = k-1
            while i > 0:
                curr.next = temp.next
                temp.next = prev.next
                prev.next = temp
                temp = curr.next
                i-= 1
            prev = curr
            count-= k
        return dummy.next