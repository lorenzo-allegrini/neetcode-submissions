class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        answer = []

        for index in range(len(nums) - 2):
            # Skip duplicate first numbers
            if index > 0 and nums[index] == nums[index - 1]:
                continue

            i = index + 1
            j = len(nums) - 1

            while i < j:
                total = nums[index] + nums[i] + nums[j]

                if total == 0:
                    answer.append([nums[index], nums[i], nums[j]])
                    i += 1
                    j -= 1

                    # Skip duplicate second and third numbers
                    while i < j and nums[i] == nums[i - 1]:
                        i += 1
                    while i < j and nums[j] == nums[j + 1]:
                        j -= 1
                elif total < 0:
                    i += 1
                else:
                    j -= 1

        return answer