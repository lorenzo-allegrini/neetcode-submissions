class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()  # Stores indices
        output = []

        for right in range(len(nums)):
            # Remove indices outside the current window
            while q and q[0] <= right - k:
                q.popleft()

            # Remove values that cannot be a future maximum:
            # the new value is at least as large and expires later
            while q and nums[q[-1]] <= nums[right]:
                q.pop()

            q.append(right)

            # Start recording once we have a complete window
            if right >= k - 1:
                output.append(nums[q[0]])

        return output