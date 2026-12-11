class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(character for character in s.lower() if character.isalnum())
        return s[::-1] == s

