class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        area = 0
        stack = []
        for index, height in enumerate(heights + [0]):
            while stack and heights[stack[-1]] > height:
                bar = stack.pop()
                left_boundary = stack[-1] if stack else -1
                width = index - left_boundary - 1
                rec = heights[bar] * (width)
                area = max(rec, area)
            stack.append(index)
        return area






        