class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        length_s1 = len(s1)

        for right in range(len(s2)):
            if s2[right] in s1:
                check_slice = s2[right:right+length_s1]
                if sorted(check_slice) == sorted(s1):
                    return True
        return False
                
