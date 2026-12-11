class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = len(height) - 1
        l_max = 0
        r_max = 0
        cumulative_water = 0
        
        while i < j:
            if height[i] < height[j]:
                l_max = max(height[i], l_max)
                cumulative_water += l_max - height[i]
                i += 1
            else:
                r_max = max(height[j], r_max)
                cumulative_water += r_max - height[j]
                j -= 1
        
        return cumulative_water




        