# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head

        length = 0
        l = head
        while l != None:
            length = length + 1
            l = l.next

        if length % 2 != 0:
            delete = length / 2
        else:
            delete = (length / 2) + 1
        
        prev = dummy
        curr = head

        i = 0
        while i < delete - 1:
            i = i + 1
            prev = prev.next
            curr = curr.next
        
        prev.next = curr.next
        return dummy.next