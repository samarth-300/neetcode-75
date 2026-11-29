# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        first = second = dummy

        #create n+1 space
        for _ in range(n+1):
            first = first.next

        # now move till end
        while first:
            first = first.next
            second = second.next
        
        # delete the node a.k.a attach the next to next node
        second.next = second.next.next

        return dummy.next
