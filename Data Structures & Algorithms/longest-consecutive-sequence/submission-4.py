class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        seq_lengths = []
        for x in nums:
            if (x-1) not in nums:
                start_from_x = []
                start_from_x.append(x)
                j = x + 1
                while j in nums:
                    start_from_x.append(j)
                    j = j+1
                seq_lengths.append(len(start_from_x)) 

        if len(seq_lengths) > 0:
            return max(seq_lengths)
        else:
            return 0
                






        