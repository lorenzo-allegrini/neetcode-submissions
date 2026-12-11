class Solution:
    import numpy as np
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        left_product = []
        right_product = []
        for index in range(len(nums)):
            if index >= 1:
                left_product.append(nums[index-1] * left_product[index-1])
            else:
                left_product.append(1)
        for index in range(len(nums) - 1, -1, -1):
            if index < len(nums) - 1:
                right_product.append(nums[index + 1] * right_product[-1])
            else:
                right_product.append(1)
        right_product.reverse()
        
        output = [left_product[i] * right_product[i] for i in range(len(nums))]
        return output
        

       