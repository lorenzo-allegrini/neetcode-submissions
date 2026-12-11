# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root is None:
            return 0
        
        queue = deque([(root, root.val)])
        result = 0
        
        while queue:
            node, max_seen = queue.popleft()
            
            if node.val >= max_seen:
                result += 1
            
            path_max = max(max_seen, node.val)

            if node.left:
                queue.append((node.left, path_max))
            if node.right:
                queue.append((node.right, path_max))
        
        return result
        