class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_speed = max(piles)
        low = 1

        while low < max_speed:
            cumulative_time = 0
            k = (max_speed + low) // 2
            for i in piles:
                cumulative_time += (i + k -1) // k
            if cumulative_time > h:
                low = k +1
            else:
                max_speed = k
        
        return low
        