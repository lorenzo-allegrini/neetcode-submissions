class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        cheapest_seen = prices[0]
        profit = 0
        while i < len(prices):
            cheapest_seen = min(cheapest_seen, prices[i])
            profit = max(profit, prices[i] - cheapest_seen)
            i += 1

        return profit

        