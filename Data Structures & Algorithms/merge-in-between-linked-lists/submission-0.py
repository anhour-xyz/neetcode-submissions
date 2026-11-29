# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeInBetween(self, list1: Optional[ListNode], a: int, b: int, list2: Optional[ListNode]) -> Optional[ListNode]:
        start = end = dummy = ListNode(next=list1)
        for _ in range(a):
            start = start.next
        
        for _ in range(b+1):
            end = end.next

        new_end = end.next
        start.next = None
        start.next = list2
        while start.next:
            start = start.next
        start.next = new_end
        return dummy.next

        