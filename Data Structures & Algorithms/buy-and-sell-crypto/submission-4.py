class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        max_profit = 0
        cheapest_seen = prices[0]
        while i < len(prices) :
            max_profit = max(prices[i] - cheapest_seen, max_profit)
            cheapest_seen = min(prices[i], cheapest_seen)
            i += 1
            
        return max_profit
                
            
