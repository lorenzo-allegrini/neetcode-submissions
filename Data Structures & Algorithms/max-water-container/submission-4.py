class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        max_water = 0
        while i < j:
            if heights[i] < heights[j]:
                water = heights[i] * (j - i)
                max_water = max(water, max_water)
                i += 1
            else:
                heights[i] >= heights[j]
                water = heights[j] * (j - i)
                max_water = max(water, max_water)
                j -= 1
        return max_water
        