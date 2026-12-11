# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        unbalanced = 1
        def height(node):
            if node is None:
                return 0
            
            l_max = height(node.left)
            r_max = height(node.right)

            if r_max - l_max > 1 or l_max - r_max > 1:
                nonlocal unbalanced
                unbalanced = 3

            return 1 + max(l_max, r_max)
        
        height(root)
        if unbalanced == 3:
            return False


        return True
        