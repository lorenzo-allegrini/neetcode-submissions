class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]
        dic_for_counting = {}
        for number in nums:
            dic_for_counting[number] = dic_for_counting.get(number, 0) + 1

        for numbers, occurence in dic_for_counting.items():
            buckets[occurence].append(numbers)

        output = []
        for r_index in range(len(nums), -1, -1):
            if buckets[r_index] != []:
                output.extend(buckets[r_index])
                if len(output) >= k:
                    return output[:k]




   





        