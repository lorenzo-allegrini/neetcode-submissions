class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        path = []

        def dfs(start, total):
            if total == target:
                result.append(path.copy())
                return
            
            if total > target:
                return
            
            for i in range(start, len(nums)):
                path.append(nums[i])

                dfs(i, total + nums[i])

                path.pop()
        
        dfs(0,0)

        return result
                