class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        maximum_frequency = 0
        no_of_switches = 0
        dictionary = {}
        longest = 0
        
        for right in range(len(s)):
            dictionary[s[right]] = dictionary.get(s[right], 0) + 1
            maximum_frequency = max(maximum_frequency, dictionary[s[right]])
        
            while right - left + 1 - maximum_frequency > k:
                dictionary[s[left]] -= 1
                left += 1
            
            longest = max(longest, right - left + 1)
        return longest
            