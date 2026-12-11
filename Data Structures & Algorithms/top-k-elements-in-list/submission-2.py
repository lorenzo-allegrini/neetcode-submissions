class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        main_dic = {}
        for num in nums: 
            main_dic[num] = main_dic.get(num, 0) + 1 # key is number and count is value
        list_of_counts_want_to_pick = sorted(main_dic.values(), reverse = True)[:k]
        output = []
        for key in main_dic.keys():
            for count in list_of_counts_want_to_pick:
                if main_dic[key] == count:
                    output.append(key)
                    break
        return output






        