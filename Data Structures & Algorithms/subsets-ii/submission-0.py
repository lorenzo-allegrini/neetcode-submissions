class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        nums = sorted(nums)

        def subs(i):
            if sorted(path.copy()) not in result:
                result.append(sorted(path.copy()))
                
            
            for index in range(i, len(nums)):
                if index > i and nums[i] == nums[i - 1]:
                    continue
                
                path.append(nums[index])
                subs(index + 1)
                path.pop()
             
                
        subs(0)
        return result
