class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        left_product = []
        for index, number in enumerate(nums):
            if index == 0:
                left_product.append(1)
            else:
                left_product.append(left_product[index - 1] * nums[index - 1])
            
        nums_reversed = nums[::-1]
        right_product = []
        for index, number in enumerate(nums_reversed):
            if index == 0:
                right_product.append(1)
            else:
                right_product.append(right_product[index - 1] * nums_reversed[index - 1])
        answer = []
        length = len(nums)
        for i in range(length):
            answer.append(left_product[i] * right_product[length - 1 - i])
        return answer

        
                

        
  
        