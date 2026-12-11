class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix) - 1
        l_row = 0
        r_row = len(matrix[0]) - 1

        while left <= right:
            k = (left + right) // 2

            if matrix[k][-1] < target: 
                left = k + 1
            elif matrix[k][-1] >= target and matrix[k][0] <= target:
                break
            else:
                right = k-1
        else:
            return False

        while l_row <= r_row:
            k_other = (l_row + r_row) // 2
            if matrix[k][k_other] == target:
                return True
            if matrix[k][k_other] < target:
                l_row = k_other + 1
            else:
                r_row = k_other - 1
        return False
        
        