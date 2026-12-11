class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        best = 0
        stack = []  # (start index, height)

        for i, height in enumerate(heights + [0]):
            start = i

            while stack and stack[-1][1] > height:
                left, h = stack.pop()
                best = max(best, h * (i - left))
                start = left

            stack.append((start, height))

        return best

            

        