# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0) # dummy node creation
        dummy.next = head
        
        length = 0  # calculating length
        l = head
        while l != None:
            length = length + 1
            l = l.next
        
        d = length - n + 1 # formula for finding n^th node

        prev = dummy
        curr = head

        i = 0
        while i < d - 1:
            i = i + 1
            curr = curr.next
            prev = prev.next
        
        prev.next = curr.next

        return dummy.next