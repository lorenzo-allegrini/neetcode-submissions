# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
    
        current = head
        prev = None

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        
        reversed_head = prev

        if n == 1:
            reversed_head = reversed_head.next
        else:
            node_before = reversed_head
            i = 1
            while i < n - 1:
                node_before = node_before.next
                i += 1
            node_before.next = node_before.next.next

        current1 = reversed_head
        prev2 = None

        while current1:
            next_node = current1.next
            current1.next = prev2
            prev2 = current1
            current1 = next_node
        return prev2
