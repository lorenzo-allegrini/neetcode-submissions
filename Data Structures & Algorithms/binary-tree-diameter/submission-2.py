# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0

        def height(node):
            nonlocal best

            if node is None:
                return 0
            
            l_max = height(node.left)
            r_max = height(node.right)
            
            best = max(best, l_max + r_max)
            return 1 + max(l_max, r_max)
        
        height(root)
        return best
        