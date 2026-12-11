class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        char_1 = {}
        char_2 = {}

        for i in s:
            char_1[i] = char_1.get(i, 0) + 1
        
        for j in t:
            char_2[j] = char_2.get(j, 0) + 1
        
        return char_1 == char_2
        
      
            
        

        