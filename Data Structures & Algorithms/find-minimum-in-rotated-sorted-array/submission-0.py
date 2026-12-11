class Solution:
    def findMin(self, nums: List[int]) -> int:
        low = 0
        high = len(nums) - 1

        while low < high:
            k = (high + low) // 2
            if nums[k] > nums[high]:
                low = k + 1
            else:
                high = k
        
        return nums[low]
        