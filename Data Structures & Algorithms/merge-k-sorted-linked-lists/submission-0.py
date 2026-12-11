# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        output = dummy
        n_lists = len(lists)
        store_vals= {}
        
        for index in range(n_lists):
            current = lists[index]
            while current:
                store_vals[current.val] = store_vals.get(current.val, 0) + 1
                current = current.next
   
        store_vals = sorted(store_vals.items())

        for key, values in store_vals:
            for _ in range(values):
                dummy.next = ListNode(key) 
                dummy = dummy.next
        
        return output.next
            



        
        