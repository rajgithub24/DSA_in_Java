# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        result_arr=[]
        for i in range(len(lists)):
            cur=lists[i]
            while cur:
                result_arr.append(cur.val)
                cur=cur.next
        result_arr.sort()
        dummy=ListNode(-1)
        curr=dummy
        for value in result_arr:
            curr.next=ListNode(value)
            curr=curr.next
        return dummy.next
        