# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = dummy = ListNode()
        tmp = head
        while tmp.next:
            tmp = tmp.next
            total = 0
            while tmp and tmp.val != 0:
                total += tmp.val
                tmp = tmp.next
            cur.next = ListNode(total)
            cur = cur.next
        return dummy.next