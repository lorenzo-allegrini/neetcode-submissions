class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        minimum = nums[0]

        while left <= right:
            k = (left + right) // 2

            minimum = min(minimum, nums[k])

            if nums[k] > nums[right]:
                left = k + 1
            else:
                right = k - 1

        return minimum

