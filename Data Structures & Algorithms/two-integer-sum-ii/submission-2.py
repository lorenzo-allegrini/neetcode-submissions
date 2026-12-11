class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        value_counter = {}
        for index, number in enumerate(numbers):
            if number in value_counter.keys():
                value_counter[number].append(index)
            else:
                value_counter[number] = []
                value_counter[number].append(index)
        for key, value in value_counter.items():
            if (target - key) in value_counter and (target - key) == (key):
                return [value_counter[key][0] + 1, value_counter[target-key][1] + 1]
            if (target - key) in value_counter:
                return [value_counter[key][0] + 1, value_counter[target-key][0] + 1]
        