class Solution:
    def longestPalindrome(self, s: str) -> str:
        start = 0
        max_len = 0
        n = len(s)

        for i in range(n):
            for left, right in [(i, i), (i, i + 1)]:

                while left >= 0 and right < n and s[left] == s[right]:

                    if right - left + 1 > max_len:
                        start = left
                        max_len = right - left + 1

                    left -= 1
                    right += 1

        return s[start:start + max_len]