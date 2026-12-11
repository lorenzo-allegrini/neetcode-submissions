class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        if len(nums) == 0:
            return 0
        start_points = [number for number in nums if (number - 1) not in nums]
        longest_length = 1
        for starts in start_points:
            length = 1
            i = 1
            while (starts + i) in nums:
                length += 1
                i += 1
            longest_length = max(length, longest_length)
        
        return longest_length

            
            

  






        