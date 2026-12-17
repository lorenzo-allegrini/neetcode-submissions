class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        prev2 = nums[0]
        if n > 1: 
            prev1 = max(nums[1], nums[0])
        else:
            return prev2
        
        if n == 2:
            return max(nums)

        # Let money[i] be max can rob from 0 -> i inclusive
        for i in range(2, n):
            current = max(prev2 + nums[i], prev1)
            prev2, prev1 = prev1, current
 
        return current