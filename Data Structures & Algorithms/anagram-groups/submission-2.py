class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        main_dic = {}
        for word in strs:
            word_dict = {}
            for char in word:
                word_dict[char] = word_dict.get(char, 0) + 1
            word_dict = sorted(word_dict.items())
            if (tuple(word_dict)) in main_dic:
                main_dic[(tuple(word_dict))].append(word)
            else:
                main_dic[(tuple(word_dict))] = [word]
        
        output = []
        for key, value in main_dic.items():
            output.append(value)
            
        return output



