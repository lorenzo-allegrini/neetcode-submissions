class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right_point = len(height) - 1
        ans = 0
        l_max = 0
        r_max = 0

        while left < right_point:
            if height[left] <= height[right_point]:
                l_max = max(height[left], l_max) 
                water = l_max - height[left]                   
                left += 1
            else:
                r_max = max(height[right_point], r_max)   
                water = r_max - height[right_point]                 
                right_point -= 1

            ans += water
        return ans






        