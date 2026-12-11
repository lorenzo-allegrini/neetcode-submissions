class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        dic = {}

        for number in nums:
            dic[number] = dic.get(number, 0) + 1
            if dic[number] > 1:
                return number
        
        

        