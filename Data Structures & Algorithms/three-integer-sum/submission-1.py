class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        answer = []
        for index, number in enumerate(nums):
            i = index + 1
            j = len(nums) - 1
            while i < j:
                our_sum = nums[i] + nums[j] + nums[index]
                if our_sum == 0 and [nums[i], nums[j], nums[index]] not in answer :
                    answer.append([nums[i], nums[j], nums[index]])
                    i += 1
                    j -= 1
                elif our_sum > 0:
                    j -= 1
                else:
                    i += 1
                
        return answer