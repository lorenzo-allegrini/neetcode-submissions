class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest_seen = 0
        length = len(s)
        start = 0
        current = set()
        for index, char in enumerate(s):
            while char in current:
                current.remove(s[start])
                start += 1

            current.add(char)
            longest_seen = max(longest_seen, index - start + 1)

        return longest_seen


        
        