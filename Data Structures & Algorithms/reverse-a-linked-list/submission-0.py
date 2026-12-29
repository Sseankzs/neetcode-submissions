# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None

        while curr:
            #save the next current
            ahead = curr.next
            # make the curr next point to prev
            curr.next = prev
            # make prev curr
            prev = curr
            # make curr to the next current
            curr = ahead
        return prev
        
