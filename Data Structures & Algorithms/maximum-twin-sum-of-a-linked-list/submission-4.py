# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:

    def getMid(self, head):
        slow = dummy = ListNode(next=head)
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None
        return second

    def reverse(self, head):
        cur = head
        pre = None
        while cur:
            temp = cur.next
            cur.next = pre
            pre = cur
            cur = temp
        return pre

    def pairSum(self, head: Optional[ListNode]) -> int:
        
        second = self.getMid(head)
        second = self.reverse(second)

        first = head
        res = 0
        while first:
            n = first.val + second.val
            res = max(res, n)
            first, second = first.next, second.next
        return res
