class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) - 1
        l_searcher = 0
        r_searcher = 0

        while left < right:
            if matrix[left][-1] < target:
                left += 1
            else:
                l_searcher = 0
                while l_searcher < len(matrix[left]) and matrix[left][l_searcher] != target:
                    l_searcher += 1
                return l_searcher < len(matrix[left])
        
        if left == right:
            if matrix[right][-1] < target:
                return False
            else:
                while r_searcher < len(matrix[right]) and matrix[right][r_searcher] != target:
                    r_searcher += 1
            
            if r_searcher < len(matrix[right]) and matrix[right][r_searcher] == target:
                return True
            
        return False


        

        