class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest_seen = 0
        left = 0
        current = set()
        for index, char in enumerate(s):
            while char in current:
                current.remove(s[left])
                left += 1
            
            current.add(char)
            longest_seen = max(longest_seen, index - left + 1)
        return longest_seen
        