class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        high = max(piles)
        low = 1
        
        while low < high:
            k = (low + high) // 2
            hours = sum((pile + k -1) // k for pile in piles)
            if hours <= h:
                high = k
            else:
                low = k + 1
                
        return low
            
        

        