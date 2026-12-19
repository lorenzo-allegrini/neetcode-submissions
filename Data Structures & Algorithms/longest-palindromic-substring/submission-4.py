class Solution:
    def longestPalindrome(self, s: str) -> str:
       
        i = 0
        j = len(s)
        best = s[0]

        while i < len(s):
            if s[i:j] == s[i:j][::-1]:
                current = s[i:j]

                if len(current) > len(best):
                    best = current
                
                j = len(s)
                i += 1
            else:
                j -= 1
            
            # if i == j:
            #     j = len(s)
            #     i += 1

        return best


 

        