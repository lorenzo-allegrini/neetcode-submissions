class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for num in nums:
            dic[num] = dic.get(num, 0) + 1

        highest_vals = sorted(dic.values(), reverse = True)[:k]
        output = []
        for key in dic.keys():
            for val in highest_vals:
                if dic[key] == val:
                    output.append(key)
                    break
        return output


        