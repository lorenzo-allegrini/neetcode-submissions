class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        main_dic = {}

        for word in strs:
            word_dic = {}
            for char in word:
                word_dic[char] = word_dic.get(char, 0) + 1
            
            if tuple(sorted(word_dic.items())) in main_dic:
                main_dic[tuple(sorted(word_dic.items()))].append(word)
            else:
                main_dic[tuple(sorted(word_dic.items()))] = [word]
        return list(main_dic.values())

        



 


        

        
        
        
    
        