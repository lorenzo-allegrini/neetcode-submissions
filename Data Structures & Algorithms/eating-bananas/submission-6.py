class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left < right:
            k = (left + right) // 2
            tot_time = 0
            for pile in piles:
                tot_time += (pile + k -1) // k

            if tot_time > h:
                left = k + 1
            else:
                right = k
            
            
        return int(left)
            

        