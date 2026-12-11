class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0
        for number in nums:
            if number - 1 not in nums:
                streak = 1
                i = 1
                while number + i in nums:
                    streak += 1
                    i += 1
                longest = max(streak, longest)
        return longest