class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        values = {}
        for index_1, value_1 in enumerate(nums):
            if (target - value_1) in values:
                return sorted([index_1, values[target - value_1]])
            values[value_1] = index_1
            
                
                
            
        