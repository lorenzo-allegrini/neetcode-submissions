class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def find_perm():
            if len(path) == len(nums):
                result.append(path.copy())
                return
            
            for num in nums:
                if num in path:
                    continue
                path.append(num)
                find_perm()
                path.pop()
        
        find_perm()
        return result