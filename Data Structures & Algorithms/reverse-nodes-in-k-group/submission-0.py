# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        store_of_vals = []
        while head:
            store_of_vals.append(head.val)
            head = head.next

        for i in range(0, len(store_of_vals) - k + 1, k):
            store_of_vals[i:i + k] = store_of_vals[i:i + k][::-1]

        answer = ListNode()
        tail = answer

        for val in store_of_vals:
            tail.next = ListNode(val)
            tail = tail.next

        return answer.next