class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 3:
            return max(nums)

        def rob_linear(start, end):
            prev2 = prev1 = 0

            for i in range(start, end):
                current = max(prev2 + nums[i], prev1)
                prev2, prev1 = prev1, current

            return prev1

        return max(rob_linear(0, n-1), rob_linear(1, n))