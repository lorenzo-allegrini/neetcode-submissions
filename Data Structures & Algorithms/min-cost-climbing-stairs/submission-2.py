class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
    
        prev2 = cost[0]
        prev1 = cost[1]
       
        for i in range(2, len(cost)):
    
            prev2, prev1 = prev1, min(prev2, prev1) + cost[i]
            
        
        return min(prev1, prev2)