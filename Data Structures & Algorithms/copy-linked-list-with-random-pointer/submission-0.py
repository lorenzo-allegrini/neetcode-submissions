"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        copies = {None: None}

        # Create a new node for every original node.
        current = head
        while current:
            copies[current] = Node(current.val)
            current = current.next

        # Connect the new nodes.
        current = head
        while current:
            copied_node = copies[current]
            copied_node.next = copies[current.next]
            copied_node.random = copies[current.random]
            current = current.next

        return copies[head]