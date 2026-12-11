class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        value_and_index = {}
        for index, num in enumerate(numbers):
            value_and_index[num] = value_and_index.get(num, [])
            value_and_index[num].append(index)
        
        for key, value in value_and_index.items():
            if target - key in value_and_index and (target - key) != key:
                return sorted([value_and_index[target - key].pop() + 1, value_and_index[key].pop() + 1])
            if target - key in value_and_index and (target - key) == key:
                return sorted([value_and_index[key].pop() + 1, value_and_index[key].pop() + 1])
            
            
      