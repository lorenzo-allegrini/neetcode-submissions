class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 0
        right = max(piles)

        while left < right:
            k = (left + right) // 2
            tot_time = 0
            for pile in piles:
                if k > 0:
                    tot_time += (pile + k -1) // k
                else:
                    left = k + 1

            if tot_time > h:
                left = k + 1
            else:
                right = k
            
            
        return int(left)
            

        