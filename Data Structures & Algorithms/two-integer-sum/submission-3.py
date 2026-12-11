class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        values = {}
        for index, value in enumerate(nums):
            if (target - value) in values.keys() and index != values[target - value]:
                return sorted([index, values[target - value]])
            values[value] = index


            
            
        


 

            
                
                
            
        