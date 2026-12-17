class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        money = [0] * (n)
        money[0] = nums[0]
        if n > 1: 
            money[1] = max(nums[1], nums[0])
        else:
            return money[0]

        # Let money[i] be max can rob from 0 -> i inclusive
        for i in range(2, n):
            money[i] = max(money[i-2] + nums[i], money[i-1])


        
        return  money[-1]