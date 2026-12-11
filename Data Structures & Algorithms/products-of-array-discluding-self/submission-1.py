class Solution:
    import numpy as np
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        if 0 not in nums:
            total = 1
            for number in nums:
                total = total * number
            for index in range(len(nums)):
                output.append(total // nums[index])
        
        if 0 in nums:
            indexes_with_0 = []
            for index in range(len(nums)):
                if nums[index] == 0:
                    indexes_with_0.append(index)
            if len(indexes_with_0) >= 2:
                for _ in range(len(nums)):
                    output.append(0)
            elif indexes_with_0[0] == 0:
                total = 1
                for number in nums[1:]:
                    total = total * number
                output.append(total)
                for index in range(len(nums) - 1):
                    output.append(0)
            else:
                total = 1
                for number in nums[:indexes_with_0[0]]:
                    total = total * number
                for number in nums[indexes_with_0[0] + 1:]:
                    total = total * number
                for index in range(len(nums)):
                    if index == indexes_with_0[0]:
                        output.append(total)
                    else:
                        output.append(0)

        return output

        