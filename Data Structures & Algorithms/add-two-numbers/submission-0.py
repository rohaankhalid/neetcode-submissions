# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        n1 = []
        curr = l1
        while curr:
            n1.append(str(curr.val))
            curr = curr.next

        n2 = []
        curr = l2
        while curr:
            n2.append(str(curr.val))
            curr = curr.next

        n1Str = "".join(n1)
        n2Str = "".join(n2)

        n1Str = n1Str[::-1]
        n2Str = n2Str[::-1]

        sumNum = str(int(n1Str) + int(n2Str))

        sumNum = sumNum[::-1]

        dummy = ListNode()
        curr = dummy
        for num in sumNum:
            curr.next = ListNode(int(num))
            curr = curr.next

        return dummy.next


'''
extract numbers from linked lists (store as a list)
add numbers
iterate through str in reverse, and create a new LL
1 2 4 421
4 5 6 659

0 8 0 1

8 0
1080
'''