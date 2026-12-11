class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = len(height) - 1
        tallest_left_seen = 0
        tallest_right_seen = 0
        water = 0
        while i < j:
            if height[i] < height[j]:
                tallest_left_seen = max(tallest_left_seen, height[i])
                water_at_index = tallest_left_seen - height[i]
                water += water_at_index
                i += 1
            else:
                tallest_right_seen = max(tallest_right_seen, height[j])
                water_at_index = tallest_right_seen - height[j]
                water += water_at_index
                j -= 1
        return water

        
       

