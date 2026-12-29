# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #find the total num of nodes
        #calculate the index of the removal node
        #find the node before it and set the next as next next
        
        #if only one, return none since it will be removed
        master = head

        if head.next == None:
            return None

        total = 1
        while head:
            if head.next:
                total += 1
            head = head.next
        index = total - n

        if index == 0:
            return master.next
        
        
        newhead = master

        count = 0
        prev = None
        while newhead:
            print(count)
            if count == index:
                prev.next = newhead.next
                
                return master
            prev = newhead
            newhead = newhead.next
            count += 1
            