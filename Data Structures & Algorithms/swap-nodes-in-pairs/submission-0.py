# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev, curr = dummy, head

        while curr and curr.next:
            nxt = curr.next.next # 2
            tmp = curr.next # 7

            prev.next = tmp
            tmp.next = curr # 7 -> 4
            curr.next = nxt # 4 -> 2

            prev = curr
            curr = curr.next

        return dummy.next

             


