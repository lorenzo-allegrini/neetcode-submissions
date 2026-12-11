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
        
        reversed_list = prev
        
        if n==1:
            reversed_list = reversed_list.next
        else:
            i = 1
            node_before = reversed_list
            while i < n-1:
                node_before = node_before.next
                i += 1
            node_before.next = node_before.next.next
    
        current = reversed_list
        prev = None

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        
        return prev