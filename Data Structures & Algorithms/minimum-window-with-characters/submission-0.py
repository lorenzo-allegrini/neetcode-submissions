class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = {}
        for char in t:
            need[char] = need.get(char, 0) + 1

        missing = len(t)
        left = 0
        best_start = 0
        best_length = len(s) + 1

        for right in range(len(s)):
            char = s[right]

            if char in need:
                if need[char] > 0:
                    missing -= 1
                need[char] -= 1

            while missing == 0:
                length = right - left + 1
                if length < best_length:
                    best_start = left
                    best_length = length

                char = s[left]
                if char in need:
                    need[char] += 1
                    if need[char] > 0:
                        missing += 1

                left += 1

        if best_length == len(s) + 1:
            return ""

        return s[best_start:best_start + best_length]