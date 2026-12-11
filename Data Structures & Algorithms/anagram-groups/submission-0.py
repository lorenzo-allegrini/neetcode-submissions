class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            counts = {}
            for character in word:
                counts[character] = counts.get(character, 0) + 1
            if tuple(sorted(counts.items())) in groups:
                groups[tuple(sorted(counts.items()))].append(word)
            else:
                groups[tuple(sorted(counts.items()))] = [word]


        return list(groups.values())


        

        
        
        
    
        