class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        money1 = [0] * (n-1)
        money2 = [0] * (n-1)
        
        if n <= 3:
            return max(nums)
        
        money1[0] = nums[0]
        money1[1] = max(nums[0], nums[1])
        for i in range(2, n-1):
            money1[i] = max(money1[i-2] + nums[i], money1[i-1])

        money2[0] = nums[1]
        money2[1] = max(nums[2], money2[0])
        for i in range(2, n-1):
            money2[i] = max(money2[i-2] + nums[i + 1], money2[i-1])

        return max(money1[-1], money2[-1])
            

        
        
        